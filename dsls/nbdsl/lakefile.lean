import Lake
open Lake DSL

/-
The reference DSL plugin. A DSL package provides its library plus a prelude
module (here `NbDsl.Notebook`) and depends on the core only through the
`Worker` library — see the repo README, "Bring your own DSL".
-/
package nbdsl where
  version := v!"1.1.0"

require «nbdsl-worker» from ".." / ".." / "worker"

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "61e98f632101feebd747533ec2eaa116c1c7bd25"

@[default_target]
lean_lib NbDsl
