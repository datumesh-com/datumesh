//! The `datumesh` command: the Datumesh local resolver. Everything is in the library,
//! [`datumesh_local::cli`]; see `datumesh --help`.

#![forbid(unsafe_code)]

use datumesh_local::cli::{main_with, CommandInfo};

/// The static Linux programs, Windows and the Mac: there the system's own allocator costs a third more processor time, and above.
#[cfg(any(target_env = "musl", windows, target_os = "macos"))]
#[global_allocator]
static ALLOCATOR: mimalloc::MiMalloc = mimalloc::MiMalloc;

fn main() {
    std::process::exit(main_with(CommandInfo { name: "datumesh", version: env!("CARGO_PKG_VERSION") }));
}
