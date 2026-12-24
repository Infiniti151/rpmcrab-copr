# zstd-sys compiles bundled C with the cc crate, which picks up RPM's CFLAGS.
# Fedora's -flto=auto -ffat-lto-objects there can leave symbols undefined at
# the final Rust link, so drop the C LTO flags for this package.
%global         _lto_cflags   %{nil}

%global         forgeurl      https://github.com/plusky/rpmcrab
%global         tag           v%{version}

Name:           rpmcrab
Version:        0.4.8
Release:        1%{?dist}
Summary:        Drop-in replacement for rpmlint, rewritten in Rust
License:        GPL-2.0-or-later AND LGPL-2.0-or-later AND MPL-2.0 AND MIT AND MIT-0 AND BSD-3-Clause AND BSD-2-Clause AND BSL-1.0 AND bzip2-1.0.6 AND Unicode-3.0 AND Unicode-DFS-2016 AND Zlib
BugURL:         https://github.com/Infiniti151/rpmcrab-copr/issues

%forgemeta

URL:            %{forgeurl}
Source0:        %{forgesource}

BuildRequires:  cargo-rpm-macros
BuildRequires:  forge-srpm-macros
BuildRequires:  gcc
BuildRequires:  clang-devel
BuildRequires:  pkgconfig(rpm)

Requires:       file
# Optional helper tools that individual checks probe for and skip when absent
Recommends:     binutils
Recommends:     desktop-file-utils
Recommends:     libappstream-glib
Recommends:     dash
Recommends:     devscripts-checkbashisms
Recommends:     rpm
Recommends:     gzip
Recommends:     bzip2
Recommends:     xz
Recommends:     zstd

%description
rpmcrab is a Rust rewrite of rpmlint, the RPM package linter. It aims to keep
rpmlint's output and exit-code contract while tightening checks to reduce false
positives.

Note: upstream targets openSUSE by default, so some findings come from SUSE
policy and may not apply to Fedora packages.

%prep
%forgesetup
%cargo_prep -N

%build
# bindgen (librpm-sys) needs the compiler builtin headers such as stddef.h
export BINDGEN_EXTRA_CLANG_ARGS="-I$(gcc -print-file-name=include)"
export CARGO_NET_OFFLINE=false
%cargo_build
env CARGO_HOME=.cargo cargo tree -e normal --prefix none --format '{p}: {l}' | sed -E 's/ \(\*\)$//; s/ \(\/[^)]*\)//' | sort -u > LICENSE.dependencies

%install
install -Dpm0755 target/rpm/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm0644 crates/%{name}/man/%{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1
install -Dpm0644 crates/%{name}/completions/%{name}.bash \
    %{buildroot}%{_datadir}/bash-completion/completions/%{name}
install -Dpm0644 crates/%{name}/completions/%{name}.zsh \
    %{buildroot}%{_datadir}/zsh/site-functions/_%{name}
install -Dpm0644 crates/%{name}/completions/%{name}.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/%{name}.fish

%check
%{buildroot}%{_bindir}/%{name} --version

%files
%license LICENSE LICENSE.dependencies
%doc README.md SECURITY.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
%{_datadir}/bash-completion/completions/%{name}
%{_datadir}/zsh/site-functions/_%{name}
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%changelog
* Thu Dec 24 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.8-1
- chore(release): bump to 0.4.8 for post-release development
- ci: adopt shared-ci-actions v1.4.0
- ci: bump shared-ci-actions pins to v1.4.2
- ci: adopt shared-ci-actions v2.0.0
- ci: fold python drift jobs and the description-coverage leg
- ci: adopt shared-ci pre-v3.0.0 main, CodeQL docs gate, constrained mutants
- build(deps): bump zip from 9.9.0 to 9.10.0 in the cargo-minor-patch group
- build(deps): bump unicode_names2 from 1.3.0 to 4.0.0
- chore(deps): refresh Cargo.lock
- ci: adopt shared-ci v3.1.0 with mutants rotation
- ... (see upstream for full release notes)

* Sat Dec 19 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.7-1
- chore(release): bump to 0.4.7 for post-release development
- fix(config): appended suppressions carry named exits
- refactor(core): replace hand-rolled URL/date/version parsing
- ci(release): fail instead of shipping unsigned when GPG secret absent
- chore: point repository metadata at geckonia/rpmcrab
- ci(release): publish crates via trusted publishing
- fix(core): report sub-checks skipped for absent tools/dictionary
- build(workspace): switch to resolver 3, keep MSRV floor
- fix(python): validity follow-ups from the #1750 review rounds
- docs: drop current-release version literals from README and DESIGN
- ... (see upstream for full release notes)

* Wed Dec 16 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.6-1
- chore(release): bump to 0.4.6 for post-release development
- fix(SpecCheck): manual-strip nested-case state, esac) and esac in $() (#1699)
- fix(SpecCheck): case-pattern ) inside a command substitution must not pop its kind (#1702)
- core: encode digests with the hex crate instead of a hand-rolled encoder
- python: use pep440_rs for PEP 440 parsing and comparison
- PythonCheck: count extra-gated requirements as declared for python-leftover-require
- fix(SpecCheck): track a second case in one statement (#1704)
- ci: lint with clippy -D warnings on macOS too
- refactor(checks): share one file-kind classifier, script dispatch, and devel/lib keywords
- refactor(checks): move polyglot/template predicates into shared, pin bare ELF
- ... (see upstream for full release notes)

* Fri Dec 04 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.5-1
- chore(release): bump to 0.4.5 for post-release development
- distro-configs: record txnupd-maintenance-tools as present in Factory
- sync-upstream-whitelists: leave blocklisted stanzas alone in both directions
- ci(dependency-review): replace deprecated deny-licenses with allow-licenses
- Derive the librpm build variables from pkg-config, and correct the build prerequisites docs
- build(deps): bump the actions-minor-patch group with 2 updates
- config: move the exit-code mapping out of the core loader; document exit 1
- build(deps): bump awalsh128/cache-apt-pkgs-action to 2.0.0 and drop execute_install_scripts
- build(deps): bump the cargo-minor-patch group across 1 directory with 5 updates
- docs: file non-blocking follow-ups as GitHub issues
- ... (see upstream for full release notes)

* Sat Nov 28 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.4-1
- ci(release): run the release on ubuntu-26.04, rebuild the baseline from source

* Sun Nov 22 2026 Infiniti151 <43163551+Infiniti151@users.noreply.github.com> - 0.4.2-1
- chore(release): bump to 0.4.2 for post-release development by @plusky in #1470
- Nit batch: #1462, #1464, #1467, #1468 follow-ups by @scarabeusiv in #1472
- OCR expansion findings across the repo by @scarabeusiv in #1469
- spellcheck: skip function references with empty parens by @scarabeusiv in #1478
- files: exempt .dwz directory entries from hidden-file-or-dir by @scarabeusiv in #1479
- binaries: system fallback for undefined symbols in multi-contributor invocations by @scarabeusiv in #1480
- TagsCheck: credit sibling program names in spelling-error by @scarabeusiv in #1482
- Nit batch: #1471, #1473, #1474, #1483, #1484, #1485, #1486 follow-ups by @scarabeusiv in #1487
- Add shlib-policy-wrong-library-version (E) and deprecated-rc-symlink (W) by @scarabeusiv in #1489
- Add missing-sysusers-provider (W), changelog-not-in-sequence (E), no-%%changelog-section (E), no-copyright-comment (W) and patch-not-defined (W) by @scarabeusiv in #1491
- ... (see upstream for full release notes)
