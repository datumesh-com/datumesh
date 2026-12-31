//! The `datumesh` command: the Datumesh local resolver. Everything is in the library,
//! [`datumesh_local::cli`]; see `datumesh --help`.

#![forbid(unsafe_code)]

use datumesh_local::cli::{main_with, CommandInfo};

/// The static Linux programs, Windows and the Mac: there the system's own allocator costs a third more processor time, and above.
#[cfg(any(target_env = "musl", windows, target_os = "macos"))]
#[global_allocator]
static ALLOCATOR: mimalloc::MiMalloc = mimalloc::MiMalloc;

/// The command's version. The test service sets `DATUMESH_BUILD` to the commit for a program that is not a release; such a
/// program says so: `0.7.2+unreleased.2d7d741`. Without it, as in every release, the version is the crate's own.
fn version() -> &'static str {
    match option_env!("DATUMESH_BUILD") {
        Some(commit) if !commit.is_empty() => {
            let short = commit.get(..7).unwrap_or(commit);
            Box::leak(format!("{}+unreleased.{short}", env!("CARGO_PKG_VERSION")).into_boxed_str())
        }
        _ => env!("CARGO_PKG_VERSION"),
    }
}

fn main() {
    std::process::exit(main_with(CommandInfo { name: "datumesh", version: version() }));
}
