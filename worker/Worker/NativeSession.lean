/-
The explicitly selected native-command owner. Its state is the actual Lean
Environment; it supplies neither CAS providers nor a language-plugin fallback.
The owner/transaction publication model is shared with the reviewed H implementation,
adapted to the current Cell.Plugin lifecycle interface.
-/
import Worker.Cell

namespace Worker.NativeSession

open Lean Elab Command

def normalizedProfile : String :=
  "{\"execution\":\"native-command-state\",\"format\":\"native-command-profile/1\",\"id\":\"lean-native-command\",\"provider_realizations\":[]}"

def profile : Cell.Profile := {
  id := "lean-native-command"
  sha256 := "462d18e203dd2d1765436c2af465f65928f4a0e621a4c8b55c68d7d29b0f2a74" }

private structure OwnerState where
  next : Nat := 0
  closed : Bool := false

private structure Owner where
  identity : String
  state : Std.Mutex OwnerState

private def Owner.close (owner : Owner) : BaseIO Unit :=
  owner.state.atomically do modify fun state => { state with closed := true }

private def Owner.fresh (owner : Owner) (kind : String) : BaseIO (Option String) :=
  owner.state.atomically do
    let state ← get
    if state.closed then return none
    set { state with next := state.next + 1 }
    return some s!"{owner.identity}:{kind}:{state.next}"

/-- Publish only prepared native state while holding the actual owner's liveness lock. -/
private def Owner.publish [Monad m] [MonadLiftT BaseIO m]
    [MonadLiftT (ST IO.RealWorld) m] [MonadFinally m]
    (owner : Owner) (action : String → String → m α) : m (Option α) :=
  owner.state.atomically do
    let state ← get
    if state.closed then return none
    let snapshot := s!"{owner.identity}:snapshot:{state.next}"
    let batch := s!"{owner.identity}:output:{state.next + 1}"
    set { state with next := state.next + 2 }
    return some (← action snapshot batch)

private structure Snapshot where
  owner : Owner
  identity : String

private inductive Phase where
  | active | aborted | committed
  deriving BEq

private structure Transaction where
  owner : Owner
  identity : String
  parent : String
  state : Std.Mutex Phase

private structure Active where
  transaction : Transaction
  parent : Environment
  preparedReferences : Option (Array String) := none

private initialize snapshotExtension : EnvExtension (Option Snapshot) ←
  registerEnvExtension (pure none)

private initialize activeExtension : EnvExtension (Option Active) ←
  registerEnvExtension (pure none)

private def unavailable (reason : String) : CommandElabM α := do
  Cell.reportFailure { stratum := some "unavailable", reason }
  throwError "{reason}"

private def start : CommandElabM (Cell.Profile × String) := do
  if let some snapshot := snapshotExtension.getState (← getEnv) then
    let closed ← snapshot.owner.state.atomically do return (← get).closed
    if closed then return ← unavailable "session_closed"
    return (profile, snapshot.owner.identity)
  let identity := (← IO.FS.readFile "/proc/sys/kernel/random/uuid").trimAscii.toString
  if identity.isEmpty then throwError "the native command owner could not allocate its identity"
  let owner : Owner := { identity, state := ← Std.Mutex.new {} }
  let some snapshotId ← owner.fresh "snapshot"
    | throwError "a fresh native owner was already closed"
  let snapshot : Snapshot := { owner, identity := snapshotId }
  modifyEnv fun environment => snapshotExtension.setState environment (some snapshot)
  return (profile, identity)

private def Transaction.abort (transaction : Transaction) : BaseIO Unit :=
  transaction.state.atomically do
    if (← get : Phase) == Phase.active then set Phase.aborted

private def prepare (transaction : Transaction) (outputs : Array Output) :
    CommandElabM Unit := do
  let environment ← getEnv
  let some active := activeExtension.getState environment
    | throwError "the native command transaction is absent"
  unless active.transaction.identity == transaction.identity do
    throwError "the native command transaction belongs to another cell"
  if active.preparedReferences.isSome then
    throwError "the native display batch was already prepared"
  for output in outputs do discard <| IO.ofExcept output.validate
  let mut references : Array String := #[]
  -- The checked local table exists in both supported native toolchains.
  -- It excludes imports and waits for kernel checking before publication.
  for (name, _) in environment.constants.map₂.toList do
    unless active.parent.contains name do
      references := references.push s!"{transaction.identity}:declaration:{name}"
  modifyEnv fun environment => activeExtension.setState environment
    (some { active with preparedReferences := some references })

private def commit (transaction : Transaction) : CommandElabM Cell.Receipt := do
  let environment ← getEnv
  let some active := activeExtension.getState environment
    | throwError "the native command transaction is absent"
  unless active.transaction.identity == transaction.identity do
    throwError "the native command transaction belongs to another cell"
  let some references := active.preparedReferences
    | throwError "the native display batch has not been completely prepared"
  let some parent := snapshotExtension.getState environment
    | throwError "the native command session lost its committed parent"
  unless parent.identity == transaction.parent do
    return ← unavailable "stale_snapshot"
  let result : Except String Cell.Receipt ← transaction.state.atomically do
    unless (← get : Phase) == Phase.active do return .error "transaction_settled"
    let committed ← transaction.owner.publish (m := Std.AtomicT Phase CommandElabM) fun snapshot batch => do
      let next := activeExtension.setState environment none
      setEnv (snapshotExtension.setState next (some { owner := transaction.owner, identity := snapshot }))
      set Phase.committed
      return ({
        transactionId := transaction.identity
        outputBatchId := batch
        resultRefs := references } : Cell.Receipt)
    return match committed with
      | some committed => .ok committed
      | none => .error "session_closed"
  match result with
  | .ok receipt => return receipt
  | .error reason => unavailable reason

private def begin : CommandElabM Cell.Active := do
  let environment ← getEnv
  if (activeExtension.getState environment).isSome then
    throwError "one native command transaction is already active"
  let some parent := snapshotExtension.getState environment
    | throwError "the native command owner was not explicitly started"
  let some transactionId ← parent.owner.fresh "transaction"
    | return ← unavailable "session_closed"
  let transaction : Transaction := {
    owner := parent.owner
    identity := transactionId
    parent := parent.identity
    state := ← Std.Mutex.new Phase.active }
  modifyEnv fun environment => activeExtension.setState environment
    (some { transaction, parent := environment })
  return {
    prepare := prepare transaction
    commit := commit transaction
    cancel := transaction.abort
    force := do transaction.abort; return #[]
    draining := pure false }

private def close : CommandElabM Unit := do
  if let some snapshot := snapshotExtension.getState (← getEnv) then
    snapshot.owner.close

/-- Explicit native mode selects this actual owner. It is never registered as a
language plugin and cannot replace an absent language implementation. -/
opaque plugin : Cell.Plugin := { startup := start, begin, close }

end Worker.NativeSession
