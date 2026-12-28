//! The `datumesh` command: the Datumesh local resolver. Everything is in the library,
//! [`datumesh_local::cli`]; see `datumesh --help`.

#![forbid(unsafe_code)]

use datumesh_local::cli::{main_with, CommandInfo};

/// The static Linux programs only: musl's own allocator costs them about a third more processor time.
#[cfg(any(target_env = "musl", feature = "mimalloc"))]
#[global_allocator]
static ALLOCATOR: mimalloc::MiMalloc = mimalloc::MiMalloc;

fn main() {
    std::process::exit(main_with(CommandInfo { name: "datumesh", version: env!("CARGO_PKG_VERSION") }));
}
