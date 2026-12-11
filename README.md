# Awesome Open-Source Rust Apps for Windows

Looking for Rust apps you can actually install on Windows? Here are <!--count-->431<!--/count--> of them: terminals, editors, command-line tools, media tools, system utilities, games, AI apps and more. Each one is open source and has a real Windows installer, package or release. Built on a Windows filter of [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) and [awesome-rust](https://github.com/rust-unofficial/awesome-rust), plus many popular apps those lists were missing.

[![Screenshot of the searchable site](docs/screenshot.png)](https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/)

**Browse it as a searchable site:** https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/

## How apps were selected

1. **Starting point.** Every app from [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0) was checked, and only those with real Windows support were kept.
2. **awesome-rust.** The Applications and Development tools sections of [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) (CC0 1.0) were checked the same way. Projects with 500+ stars that ship Windows builds were added; servers, blockchain nodes and libraries were left out.
3. **Extended.** Many well-known apps those lists do not cover were added, found through GitHub search, winget/Scoop/Chocolatey, other curated lists and community posts.
4. **Verified.** Each app is written in Rust, has an open-source licence, is not archived, and has real Windows support: a Windows installer (`.exe`/`.msi`), a winget/Scoop/Chocolatey package, a Windows release build, or a stated Windows platform.

Left out: macOS-only apps, apps that only *plan* Windows support or run only through WSL, source-available or non-open-source licences, and libraries or frameworks. Apps marked *beta*/*preview* have early-stage Windows builds.

Star counts are refreshed weekly by a GitHub Action, which also flags archived or missing repositories.

## Contents

- [Tools & Utilities](#tools--utilities) (201)
- [Communication](#communication) (3)
- [Cloud Storage](#cloud-storage) (3)
- [Database](#database) (10)
- [Development](#development) (48)
- [Finance](#finance) (5)
- [Notes & Writing](#notes--writing) (16)
- [Office](#office) (1)
- [Productivity](#productivity) (13)
- [Reading & Research](#reading--research) (4)
- [Input Methods](#input-methods) (3)
- [Graphics & Design](#graphics--design) (17)
- [Video & Audio](#video--audio) (32)
- [Games](#games) (10)
- [AI & Machine Learning](#ai--machine-learning) (65)

## Tools & Utilities

- [Terminals & SSH](#terminals--ssh) (29)
- [Network & Proxy](#network--proxy) (20)
- [API & Traffic Debugging](#api--traffic-debugging) (6)
- [System Monitors & Disk Tools](#system-monitors--disk-tools) (24)
- [Download Managers](#download-managers) (7)
- [Git, DevOps & Code Search](#git-devops--code-search) (24)
- [Code Editors & IDEs](#code-editors--ides) (9)
- [Browsers & Link Routing](#browsers--link-routing) (5)
- [Launchers, Docks & Clipboard](#launchers-docks--clipboard) (9)
- [Input, Remote & Device Control](#input-remote--device-control) (11)
- [File, Media & Document Tools](#file-media--document-tools) (27)
- [Command-Line Utilities](#command-line-utilities) (11)
- [Notes, Tasks & Mail](#notes-tasks--mail) (8)
- [Security & Encryption](#security--encryption) (5)
- [Privacy & Misc](#privacy--misc) (6)

### Terminals & SSH

- [Alacritty](https://github.com/alacritty/alacritty) - A GPU-accelerated terminal emulator focused on simplicity and performance. `Windows · macOS · Linux`
- [Atuin](https://github.com/atuinsh/atuin) - A shell history replacement that stores history in a searchable database with optional encrypted sync. `Windows · macOS · Linux`
- [brush](https://github.com/reubeno/brush) - A bash- and POSIX-compatible shell. `Windows · macOS · Linux`
- [buffTerm](https://github.com/shaguocgl/buff-term) - AI-powered desktop SSH manager for natural-language server management. `Windows · macOS`
- [con](https://github.com/nowledge-co/con-terminal) - A GPU-accelerated terminal emulator with a terminal-native AI harness. `Windows · macOS · Linux`
- [IntelliShell](https://github.com/lasantosr/intelli-shell) - Bookmarks, searches and fills in command templates in your shell. `Windows · macOS · Linux`
- [McFly](https://github.com/cantino/mcfly) - Replaces shell history search with a smarter, context-aware search. `Windows · macOS · Linux`
- [Nushell](https://github.com/nushell/nushell) - A shell that treats command output as structured data such as tables and records. `Windows · macOS · Linux`
- [OmnySSH](https://github.com/timhartmann7/omnyssh) - An SSH client and server manager with GUI and TUI, tabbed terminals, SFTP and live metrics. `Windows · macOS · Linux`
- [Oryxis](https://github.com/wilsonglasser/oryxis) - A modern SSH client and terminal with an encrypted vault, SFTP, and port forwarding. `Windows · macOS · Linux`
- [OxideTerm](https://github.com/AnalyseDeCircuit/oxideterm) - Native terminal and remote-access client supporting SSH, Mosh, SFTP, Docker, Serial, Telnet, RDP/VNC/SPICE and tunnels, with a built-in IDE and AI/MCP integration. `Windows · macOS · Linux`
- [Pebrel](https://github.com/Kuddev/pebrel) - A GPU-accelerated terminal with SSH workspaces and first-class AI CLI workflows. `Windows · macOS · Linux`
- [psmux](https://github.com/psmux/psmux) - A native Windows terminal multiplexer compatible with tmux commands, written in Rust. `Windows`
- [Rio](https://github.com/raphamorim/rio) - A GPU-accelerated terminal emulator built on WebGPU. `Windows · macOS · Linux`
- [RSSH](https://github.com/rssh-org/rssh) - A cross-platform SSH workspace with SFTP, containers, Kubernetes, and AI-assisted operations. `Windows · macOS · Linux`
- [ShellRS](https://github.com/since2006/shell-rs) - A cross-platform SSH client with GPU-rendered UI, host management, SFTP, and port forwarding. `Windows · macOS · Linux`
- [Sheprd](https://github.com/sheprd-labs/sheprd) - A native client for viewing terminal sessions, workspaces, and agent activity. `Windows · macOS · Linux`
- [SSHFire](https://github.com/aralozaltin/sshfire) - A desktop SSH client with saved servers, tabbed terminals, SFTP, and live server metrics. `Windows · macOS · Linux`
- [Starship](https://github.com/starship/starship) - A customizable cross-shell prompt that shows contextual information about the current directory and tools. `Windows · macOS · Linux`
- [tealdeer](https://github.com/tealdeer-rs/tealdeer) - Fast tldr client that shows simplified community-maintained command-line help pages. `Windows · macOS · Linux`
- [tern](https://github.com/your-moon/tern) - A native SSH client with saved hosts, SFTP, splits, and snippets. `Windows · macOS · Linux` _(Windows build is a preview)_
- [ThinkTerm](https://github.com/RoversX/ThinkTerm) - A terminal with persistent sessions and AI agent support across devices. `Windows · macOS · Linux`
- [Trinidad Head](https://github.com/nicedreamzapp/trinidad-head) - A cross-platform terminal with neon glass windows and AI agent support. `Windows · macOS · Linux`
- [tty7](https://github.com/l0ng-ai/tty7) - A terminal workbench with persistent sessions, SSH, and coding agent support. `Windows · macOS · Linux`
- [TunnelFlow](https://github.com/XRSec/TunnelFlow) - Cross-platform SSH tunnel and port forwarding manager. `Windows · macOS · Linux`
- [Warp](https://github.com/warpdotdev/warp) - A terminal with built-in AI agent features, with its client source released under AGPL-3.0. `Windows · macOS · Linux`
- [WezTerm](https://github.com/wezterm/wezterm) - A GPU-accelerated terminal emulator and multiplexer configured with Lua. `Windows · macOS · Linux`
- [Zellij](https://github.com/zellij-org/zellij) - A terminal workspace and multiplexer with layouts, panes, tabs and a plugin system. `Windows · macOS · Linux`
- [zoxide](https://github.com/ajeetdsouza/zoxide) - A directory-jumping command that learns frequently used paths, as a replacement for cd. `Windows · macOS · Linux`

### Network & Proxy

- [AdGuardian-Term](https://github.com/lissy93/AdGuardian-Term) - Real-time traffic monitoring and statistics for an AdGuard Home instance in the terminal. `Windows · macOS · Linux` _(Requires AdGuard Home)_
- [bore](https://github.com/ekzhang/bore) - A simple CLI for exposing local ports through a tunnel. `Windows · macOS · Linux`
- [Clash of Rust](https://github.com/Fu021/Clash-of-Rust) - A cross-platform Mihomo proxy client for desktop and Android. `Windows · macOS · Linux`
- [Clash Verge](https://github.com/clash-verge-rev/clash-verge-rev) - A cross-platform Clash Meta GUI client for Windows, macOS, and Linux. `Windows · macOS · Linux`
- [Crossbow](https://github.com/Richard-Zhang1019/Crossbow) - A desktop proxy client for macOS and Windows with Mihomo and sing-box support. `Windows · macOS · Linux`
- [EasyTier](https://github.com/EasyTier/EasyTier) - Decentralized mesh VPN with WireGuard support, with CLI and GUI clients. `Windows · macOS · Linux`
- [gping](https://github.com/orf/gping) - Ping tool that plots latency to hosts as a live terminal graph. `Windows · macOS · Linux`
- [kftray](https://github.com/hcavarsan/kftray) - Manager for kubectl port-forwards and reverse tunnels to expose local services, with GUI and TUI. `Windows · macOS · Linux`
- [miniserve](https://github.com/svenstaro/miniserve) - Serves files and folders over HTTP from the command line. `Windows · macOS · Linux`
- [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) - The VPN client app for the Mullvad VPN service, with a daemon and CLI written in Rust. `Windows · macOS · Linux`
- [Nostr VPN](https://github.com/mmalmi/nostr-vpn) - A private mesh VPN with local keys and no provider account. `Windows · macOS · Linux`
- [rathole](https://github.com/rathole-org/rathole) - A lightweight reverse proxy for NAT traversal, an alternative to frp and ngrok. `Windows · macOS · Linux`
- [RustNet](https://github.com/domcyrus/rustnet) - A terminal tool that shows which applications are making network connections, with per-process traffic and connection state. `Windows · macOS · Linux`
- [simple-http-server](https://github.com/TheWaWaR/simple-http-server) - A simple static file HTTP server with uploads and HTTPS. `Windows · macOS · Linux`
- [SiteOne Crawler](https://github.com/janreges/siteone-crawler) - A website crawler and analyzer for SEO, security, accessibility and performance. `Windows · macOS · Linux`
- [Sniffnet](https://github.com/GyulyVGC/sniffnet) - A cross-platform app to comfortably monitor your network traffic. `Windows · macOS · Linux`
- [Trippy](https://github.com/fujiapple852/trippy) - A network diagnostic tool combining traceroute and ping in a terminal UI. `Windows · macOS · Linux`
- [Whilo Trace](https://github.com/Whilo-Labs/whilo-trace) - Network diagnostic tool for tracing routes and monitoring latency and packet loss. `Windows · macOS · Linux`
- [Zephyr](https://github.com/Juwan-Hwang/Zephyr) - A cross-platform Mihomo (Clash Meta) desktop proxy client. `Windows · macOS · Linux`
- [Zond](https://github.com/zond-rs/zond) - Network scanner for discovering hosts, ports, services, and patched distro vulnerabilities. `Windows · macOS · Linux`

### API & Traffic Debugging

- [ATAC](https://github.com/Julien-cpsn/ATAC) - A terminal-based API client similar to Postman. `Windows · macOS · Linux`
- [Cyber API](https://github.com/vicanso/cyberapi) - A native desktop client for sending and debugging API requests. `Windows · macOS · Linux`
- [Librium](https://github.com/Daloshka/Librium) - A desktop HTTP, HTTPS, and WebSocket inspector with request history. `Windows · macOS · Linux`
- [Proxelar](https://github.com/emanuele-em/proxelar) - A scriptable proxy for inspecting, intercepting, replaying and rewriting HTTP(S) and WebSocket traffic. `Windows · macOS · Linux`
- [ProxyCrab](https://github.com/Yricky/proxycrab) - An HTTP/HTTPS traffic inspector and debugger with Lua scripting and session sharing. `Windows · macOS · Linux`
- [Yaak](https://github.com/mountain-loop/yaak) - A desktop API client for REST, GraphQL, WebSocket, SSE, and gRPC. `Windows · macOS · Linux`

### System Monitors & Disk Tools

- [Argus](https://github.com/Ray-lea/Argus) - A task manager for Windows built with Rust and GPUI. `Windows`
- [bandwhich](https://github.com/imsnif/bandwhich) - Shows current network bandwidth use by process, connection and remote host. `Windows · macOS · Linux` _(Requires Npcap)_
- [bottom](https://github.com/ClementTsang/bottom) - A terminal-based process and system resource monitor with graphs. `Windows · macOS · Linux`
- [cleaner](https://github.com/vyrti/cleaner) - Disk space usage analyzer and cleaner in the style of ncdu. `Windows · macOS · Linux`
- [Czkawka / Krokiet](https://github.com/qarmin/czkawka) - A tool that finds duplicate files, empty folders, similar images and other redundant files, with GUI and CLI front ends. `Windows · macOS · Linux`
- [disktree](https://github.com/tobi/disktree) - A disk usage visualizer that renders nested rectangles sized by actual space. `Windows · macOS · Linux`
- [diskwatch](https://github.com/matthart1983/diskwatch) - Read-only disk diagnostics in the terminal: activity, capacity, health and busy files. `Windows · macOS · Linux`
- [dua](https://github.com/Byron/dua-cli) - Interactive terminal tool to view disk space usage and delete unwanted data. `Windows · macOS · Linux`
- [dust](https://github.com/bootandy/dust) - Disk usage tool, a more intuitive du with a directory tree and bar chart. `Windows · macOS · Linux`
- [Ebb](https://github.com/ege-arhan/ebb) - Cross-platform disk cleaner with AI-assisted cleanup plans; it never deletes files without approval. `Windows · macOS · Linux`
- [fclones](https://github.com/pkolaczk/fclones) - A fast duplicate file finder and remover. `Windows · macOS · Linux`
- [FlashTester](https://github.com/Dissimilis/FlashTester) - Tests USB drives, SD cards, and disks for fake capacity, data loss, and speed. `Windows · Linux`
- [MangoDisk](https://github.com/harry0703/MangoDisk) - Disk cleanup, storage analysis, and privacy protection for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [NeoHtop](https://github.com/Abdenasser/neohtop) - A lightweight cross-platform system monitor with process management. `Windows · macOS · Linux`
- [netwatch](https://github.com/matthart1983/netwatch) - Network diagnostics in the terminal for traffic, connections and network behaviour. `Windows · macOS · Linux`
- [pik](https://github.com/jacek-kurlit/pik) - Interactively find and kill processes from the terminal. `Windows · macOS · Linux`
- [procs](https://github.com/dalance/procs) - A modern replacement for ps with colored, searchable process lists. `Windows · macOS · Linux`
- [Pueue](https://github.com/Nukesor/pueue) - Queues and manages long-running shell commands in the background. `Windows · macOS · Linux`
- [rigtop](https://github.com/akivajp/rigtop) - System monitor for workstations, laptops and NAS, with TUI and GUI. `Windows · macOS · Linux`
- [Rscoop](https://github.com/AmarBego/Rscoop) - Graphical front end for the Scoop package manager on Windows. `Windows`
- [Scaphandre](https://github.com/hubblo-org/scaphandre) - Measures the energy consumption of systems and applications. `Windows · Linux`
- [SquirrelDisk](https://github.com/adileo/squirreldisk) - A fast, cross-platform disk space analyzer with safe cleanup. `Windows · macOS · Linux`
- [TMOP](https://github.com/tekikaito/tmop) - A cross-platform task manager and hardware performance monitor for Windows, Linux, and macOS. `Windows · macOS · Linux`
- [TreeMap](https://github.com/Prithvi-Web/TreeMap-Disk-Visualizer) - A cross-platform disk space visualizer with charts, treemap views, and file cleanup. `Windows · macOS · Linux`

### Download Managers

- [FluxDown](https://github.com/zerx-lab/FluxDown) - Multi-protocol downloader for HTTP, BitTorrent, ED2K, and streaming. `Windows · macOS · Linux`
- [hydra](https://github.com/ja7ad/hydra) - A multi-source file download engine with resume and retries. `Windows · macOS · Linux`
- [Multron Download Manager](https://github.com/Multron-Community/Multron-Download-Manager) - A cross-platform download manager for files, online videos, and torrents. `Windows · macOS · Linux`
- [OmniGet](https://github.com/tonhowtf/omniget) - Downloader for YouTube, music and online courses with a local MCP server. `Windows · macOS · Linux`
- [Open Video Downloader](https://github.com/jely2002/youtube-dl-gui) - Cross-platform GUI for youtube-dl built with Tauri and Vue. `Windows · macOS · Linux`
- [Prism](https://github.com/FortoGraphy/prism-download-manager) - A cross-platform download manager for Windows, macOS, and Linux. `Windows · macOS · Linux`
- [Risuko](https://github.com/YueMiyuki/Risuko) - Full-featured download manager with a desktop app and CLI. `Windows · macOS · Linux`

### Git, DevOps & Code Search

- [ast-grep](https://github.com/ast-grep/ast-grep) - CLI tool for structural code search, lint and rewriting using AST patterns. `Windows · macOS · Linux`
- [delta](https://github.com/dandavison/delta) - A syntax-highlighting pager for git, diff and grep output with side-by-side views. `Windows · macOS · Linux`
- [difftastic](https://github.com/Wilfred/difftastic) - A structural diff tool that understands syntax and compares files by their parse trees. `Windows · macOS · Linux`
- [dowse](https://github.com/HenryZhang-ZHY/dowse) - Search code across many local repositories at once, from desktop or CLI. `Windows · macOS · Linux`
- [EasyAlias](https://github.com/hannesgnann-hub/easyalias) - A cross-platform CLI tool for managing command aliases and automating commands. `Windows · macOS · Linux`
- [Git Agent](https://github.com/adoin/git-Agent) - A cross-platform native Git client. `Windows · macOS · Linux`
- [git-cliff](https://github.com/orhun/git-cliff) - Generates changelogs from Git history using conventional commits. `Windows · macOS · Linux`
- [gitlogue](https://github.com/unhappychoice/gitlogue) - Replays Git commits as animated typing in the terminal. `Windows · macOS · Linux`
- [gitoxide](https://github.com/GitoxideLabs/gitoxide) - A pure Rust implementation of Git with the gix and ein command-line tools. `Windows · macOS · Linux`
- [GitQL](https://github.com/AmrDeveloper/GQL) - Queries Git repositories with an SQL-like language. `Windows · macOS · Linux`
- [GitScry](https://github.com/WodenJay/GitScry) - Turns local Git history into a searchable memory of how a codebase evolved. `Windows · macOS · Linux`
- [gitui](https://github.com/gitui-org/gitui) - A terminal UI for Git with staging, commits, branches, and diff viewing. `Windows · macOS · Linux`
- [JET.Pilot](https://github.com/unxsist/jet-pilot) - A native desktop client for managing Kubernetes clusters and cloud accounts. `Windows · macOS · Linux`
- [Jujutsu (jj)](https://github.com/jj-vcs/jj) - A Git-compatible version control system with a working-copy-as-commit model and automatic rebasing. `Windows · macOS · Linux`
- [onefetch](https://github.com/o2sh/onefetch) - Shows a summary of a Git repository's project and code stats in the terminal. `Windows · macOS · Linux`
- [oxker](https://github.com/mrjackwills/oxker) - A terminal UI to view and control Docker containers. `Windows · macOS · Linux`
- [prek](https://github.com/j178/prek) - A fast Git hook manager, a drop-in alternative to pre-commit. `Windows · macOS · Linux`
- [ripgrep](https://github.com/BurntSushi/ripgrep) - A line-oriented recursive search tool that applies regex patterns while respecting gitignore rules. `Windows · macOS · Linux`
- [ripgrep-all](https://github.com/phiresky/ripgrep-all) - Searches inside PDFs, e-books, Office documents and archives with ripgrep. `Windows · macOS · Linux`
- [scooter](https://github.com/thomasschafer/scooter) - Interactive find-and-replace across files in the terminal. `Windows · macOS · Linux`
- [sfsu](https://github.com/winpax/sfsu) - Fast command-line implementation of Scoop package manager commands. `Windows`
- [StoneSVN](https://github.com/firzen/StoneSVN) - A cross-platform SVN client for reviewing changes and managing partial commits. `Windows · macOS · Linux`
- [tuicr](https://github.com/agavra/tuicr) - A terminal code review tool with Vim keybindings. `Windows · macOS · Linux`
- [Worktrunk](https://github.com/max-sixty/worktrunk) - A CLI for managing Git worktrees, designed for running AI agents in parallel. `Windows · macOS · Linux`

### Code Editors & IDEs

- [Edit](https://github.com/microsoft/edit) - A simple terminal text editor from Microsoft. `Windows · macOS · Linux`
- [Fresh](https://github.com/sinelaw/fresh) - A terminal IDE and text editor that is easy to learn, with a desktop build. `Windows · macOS · Linux`
- [Helix](https://github.com/helix-editor/helix) - A modal text editor written in Rust, inspired by Kakoune and Neovim, with built-in LSP and tree-sitter support. `Windows · macOS · Linux`
- [Ki Editor](https://github.com/ki-editor/ki-editor) - A multi-cursor modal editor built on syntax-aware selections. `Windows · macOS · Linux`
- [kibi](https://github.com/ilai-deutel/kibi) - A tiny terminal text editor written in under 1024 lines of code. `Windows · macOS · Linux`
- [OpenIDEA](https://github.com/l0ng-ai/openidea) - An IntelliJ-style IDE for editing and managing code projects. `Windows · macOS · Linux`
- [Ox](https://github.com/curlpipe/ox) - A simple but flexible terminal text editor. `Windows · macOS · Linux`
- [SideX](https://github.com/Sidenai/sidex) - A lightweight, cross-platform VS Code alternative. `Windows · macOS · Linux`
- [Wu](https://github.com/dstrml/wu) - A fast, lightweight native code editor focused on core editing. `Windows · macOS · Linux`

### Browsers & Link Routing

- [Donut Browser](https://github.com/donutbrowser/donutbrowser) - A cross-platform browser for managing isolated profiles and accounts. `Windows · macOS · Linux`
- [LinkUnbound](https://github.com/rgdevment/LinkUnbound) - A browser picker that routes links by site, app, or browser profile. `Windows · macOS · Linux`
- [MDowser](https://github.com/MDowser/MDowser) - A fast, lightweight, cross-platform browser for Markdown sites over HTTPS and local files, rendered natively without a webview or JavaScript execution. `Windows · macOS · Linux`
- [Servo](https://github.com/servo/servo) - An experimental parallel web browser engine with a demo browser. `Windows · macOS · Linux` _(Nightly builds)_
- [Tarn](https://github.com/Quavon-dev/tarn-browser) - A privacy-first, keyboard-driven browser with profiles, tab management, themes, and AI assistance. `Windows · macOS · Linux`

### Launchers, Docks & Clipboard

- [Asyar](https://github.com/Xoshbin/asyar) - Extensible keyboard-driven application launcher with a plugin system, similar to Raycast and Alfred. `Windows · macOS · Linux`
- [Dashledge](https://github.com/dgruhin-hrizn/dashledge) - Touch dashboard with live widgets for the CORSAIR XENEON EDGE screen. `Windows · macOS · Linux`
- [EcoPaste](https://github.com/ayangweb/EcoPaste) - A local-first clipboard manager for macOS and Windows. `Windows · macOS`
- [GlazeWM](https://github.com/glzr-io/glazewm) - A tiling window manager for Windows inspired by i3, configured with YAML. `Windows`
- [Kopi](https://github.com/code-devanshu/kopi) - An open-source clipboard manager for syncing copied content across computers. `Windows · macOS`
- [Look](https://github.com/kunkka19xx/look) - Keyboard-first desktop launcher with offline search. `Windows · macOS · Linux`
- [RustCast](https://github.com/MystikoLab/rustcast) - Fast launcher for apps, tools, and workflows. `Windows · macOS`
- [Seelen UI](https://github.com/eythaann/Seelen-UI) - Customizable desktop environment for Windows 10/11 with a tiling window manager, dock, toolbar and launcher. `Windows`
- [smabar](https://github.com/PleasePrompto/smabar) - A screen-edge app dock for apps, files, and websites, extendable with plugins. `Windows · macOS · Linux`

### Input, Remote & Device Control

- [Another](https://github.com/Zfinix/another) - Mirror and control Android phones from your desktop, with an MCP server for AI agents. `Windows · macOS · Linux` _(Windows support experimental)_
- [Clickless](https://github.com/smresponsibilities/clickless) - Keyboard-driven pointer control with nested target grids and Vim-style cursor movement. `Windows · macOS · Linux`
- [HopToDesk](https://gitlab.com/hoptodesk/hoptodesk) - A free remote access platform for connecting to and managing devices. `Windows · macOS · Linux`
- [kanata](https://github.com/jtroo/kanata) - Cross-platform keyboard remapper with layers, tap-hold and macros configured through a text file. `Windows · macOS · Linux`
- [Lan Mouse](https://github.com/feschber/lan-mouse) - Shares mouse and keyboard between computers over a LAN. `Windows · macOS · Linux`
- [MagicInput](https://github.com/betoxf/Magicinput) - A cross-platform keyboard and mouse sharing tool for controlling Mac and Windows PCs. `Windows · macOS · Linux`
- [OBDium](https://github.com/provrb/obdium) - On-board diagnostics software for reading car data through an OBD-II adapter. `Windows · macOS · Linux`
- [OpenLogi](https://github.com/AprilNEA/OpenLogi) - Open-source Logitech mouse configurator for buttons, DPI, and SmartShift. `Windows · macOS · Linux`
- [OpenTypeless](https://github.com/tover0314-w/opentypeless) - A cross-platform desktop tool for global AI voice input. `Windows · macOS · Linux`
- [Rayhunter](https://github.com/EFForg/rayhunter) - Detects cell-site simulators (IMSI catchers) using a supported mobile hotspot; installed from your PC. `Windows · macOS · Linux` _(Requires a supported hotspot)_
- [RustDesk](https://github.com/rustdesk/rustdesk) - An open-source remote desktop application that works as an alternative to TeamViewer and AnyDesk, with self-hosting support. `Windows · macOS · Linux`

### File, Media & Document Tools

- [Arke](https://github.com/Koimsurai/Arke) - A file explorer for Windows built with Rust and GPUI. `Windows`
- [bat](https://github.com/sharkdp/bat) - A cat clone with syntax highlighting and git integration. `Windows · macOS · Linux`
- [broot](https://github.com/Canop/broot) - Terminal file manager for navigating directory trees with fuzzy search. `Windows · macOS · Linux`
- [Chipmunk](https://github.com/esrlabs/chipmunk) - A log file viewer and analyzer for very large files. `Windows · macOS · Linux`
- [EdenExplorer](https://github.com/mtucciarone/EdenExplorer) - A Windows 11 file explorer written in Rust as a replacement for File Explorer. `Windows`
- [Elio](https://github.com/elio-fm/elio) - A fast, batteries-included terminal file manager. `Windows · macOS · Linux`
- [eza](https://github.com/eza-community/eza) - A modern replacement for the ls command with colours, icons and git status integration. `Windows · macOS · Linux`
- [fd](https://github.com/sharkdp/fd) - A fast and user-friendly alternative to the find command. `Windows · macOS · Linux`
- [flipfile](https://github.com/wcksnrdn/flipfile) - A desktop file converter for images, PDFs, Office documents, and media. `Windows · macOS · Linux`
- [Flying Carpet](https://github.com/spieglt/FlyingCarpet) - File transfer between Android, iOS, Linux, macOS and Windows over ad hoc WiFi without network infrastructure. `Windows · macOS · Linux`
- [fuc](https://github.com/SUPERCILEX/fuc) - Fast parallel replacements for rm and cp (rmz and cpz). `Windows · macOS · Linux`
- [hexyl](https://github.com/sharkdp/hexyl) - A colored command-line hex viewer. `Windows · macOS · Linux`
- [Lap](https://github.com/julyx10/lap) - Local photo manager with AI search and media support. `Windows · macOS · Linux`
- [lsd](https://github.com/lsd-rs/lsd) - A modern ls replacement with colors, icons and tree view. `Windows · macOS · Linux`
- [Ludusavi](https://github.com/mtkennerly/ludusavi) - Backup tool for PC game saves with GUI and CLI. `Windows · macOS · Linux`
- [mcat](https://github.com/Skardyy/mcat) - Views images, videos, PDFs and Markdown in the terminal. `Windows · macOS · Linux`
- [MetaClean](https://github.com/Moresyl/metaclean) - A local tool that removes private metadata from files before sharing. `Windows · macOS · Linux`
- [nomino](https://github.com/yaa110/nomino) - A batch file renaming tool using regex, sorting and maps. `Windows · macOS · Linux`
- [ouch](https://github.com/ouch-org/ouch) - Command-line tool for compressing and decompressing files in many archive formats. `Windows · macOS · Linux`
- [Panoply](https://github.com/anzal1/panoply) - An offline file toolkit for PDFs, images, video, audio, OCR, and ID photos. `Windows · macOS · Linux`
- [Ruffle](https://github.com/ruffle-rs/ruffle) - An Adobe Flash Player emulator with a desktop application and browser extension. `Windows · macOS · Linux`
- [rustic](https://github.com/rustic-rs/rustic) - Fast, encrypted, deduplicated backups, compatible with restic repositories. `Windows · macOS · Linux`
- [RustyFiles](https://github.com/gelenmedya/rustyfiles) - File manager for Windows and macOS with tabs, dual panes, archives as folders and quick previews. `Windows · macOS`
- [Spacedrive](https://github.com/spacedriveapp/spacedrive) - A file explorer built on a virtual distributed filesystem that indexes and manages files across devices and locations. `Windows · macOS · Linux`
- [tailspin](https://github.com/bensadeh/tailspin) - Highlights log files for easier reading. `Windows · macOS · Linux`
- [uutils coreutils](https://github.com/uutils/coreutils) - Cross-platform Rust rewrite of the GNU coreutils command-line utilities. `Windows · macOS · Linux`
- [Yazi](https://github.com/sxyazi/yazi) - A terminal file manager based on async I/O with image preview and plugin support. `Windows · macOS · Linux`

### Command-Line Utilities

- [grex](https://github.com/pemistahl/grex) - Generates regular expressions from example strings. `Windows · macOS · Linux`
- [hck](https://github.com/sstadick/hck) - A faster, friendlier cut for splitting columns of text. `Windows · macOS · Linux`
- [jnv](https://github.com/ynqa/jnv) - An interactive JSON viewer and jq filter editor. `Windows · macOS · Linux`
- [jsongrep](https://github.com/micahkepe/jsongrep) - A path query tool for JSON, YAML, TOML and other formats. `Windows · macOS · Linux`
- [mq](https://github.com/harehare/mq) - A jq-like query language for processing Markdown on the command line. `Windows · macOS · Linux`
- [pastel](https://github.com/sharkdp/pastel) - Generates, analyzes, converts and manipulates colors from the command line. `Windows · macOS · Linux`
- [sig](https://github.com/ynqa/sig) - Interactive grep over streaming input. `Windows · macOS · Linux`
- [skim](https://github.com/skim-rs/skim) - A fuzzy finder for the command line, similar to fzf. `Windows · macOS · Linux`
- [television](https://github.com/alexpasmantier/television) - A fast, hackable fuzzy finder for files, text and other sources. `Windows · macOS · Linux`
- [weathr](https://github.com/Veirt/weathr) - A terminal weather app with ASCII animations. `Windows · macOS · Linux`
- [wthrr](https://github.com/ttytm/wthrr-the-weathercrab) - A weather companion for the terminal. `Windows · macOS · Linux`

### Notes, Tasks & Mail

- [Brink](https://github.com/StepanBlaha/Brink) - A screen-edge notch keeping Notion pages and tasks one hover away. `Windows · macOS`
- [DayApp](https://github.com/faraz-35/dayapp) - A native today list with auto-journaling that logs every action you take. `Windows · macOS · Linux`
- [Flectar Mail](https://github.com/flectar/mail) - Offline-first mail, calendar, and contacts client. `Windows · macOS · Linux`
- [Folyn](https://github.com/linyimin0812/folyn) - A local-first knowledge workspace supporting markdown, whiteboard, ER diagrams, and plugins. `Windows · macOS`
- [Markview](https://github.com/szdytom/markview) - A fast, native Markdown reader with publication-quality typography that renders math, code and tables without a browser or WebView. `Windows · macOS · Linux`
- [PinkDown](https://github.com/3xian/PinkDown) - A native split-pane Markdown editor and reader with instant startup. `Windows · macOS`
- [todofy](https://github.com/salarzeidanlou/todofy) - Task manager with smart lists, recurring tasks, Pomodoro, reminders, and tray support. `Windows · macOS · Linux`
- [VisiGrid](https://github.com/VisiGrid/VisiGrid) - A fast, keyboard-first, local-only spreadsheet with a shared CLI formula engine. `Windows · macOS · Linux`

### Security & Encryption

- [envio](https://github.com/humblepenguinn/envio) - Stores and manages encrypted environment variable profiles. `Windows · macOS · Linux`
- [feroxbuster](https://github.com/epi052/feroxbuster) - A fast recursive content discovery tool for web security testing. `Windows · macOS · Linux`
- [rage](https://github.com/str4d/rage) - A simple, modern file encryption tool implementing the age format. `Windows · macOS · Linux`
- [RustScan](https://github.com/bee-san/RustScan) - A fast port scanner that can pipe results into Nmap. `Windows · macOS · Linux`
- [ssh-vault](https://github.com/ssh-vault/ssh-vault) - Encrypts and decrypts secrets with SSH keys. `Windows · macOS · Linux`

### Privacy & Misc

- [404ME](https://github.com/DamienDrash/404me) - A local desktop app and CLI (alpha) that drafts GDPR objection and erasure requests to data brokers and people-search sites, tracks deadlines and prepares reminders and complaints to data protection authorities. `Windows · macOS · Linux`
- [Beav](https://github.com/Jamailar/Beav) - AI workspace for Xiaohongshu research, asset management, and content creation. `Windows · macOS · Linux`
- [BongoCat](https://github.com/ayangweb/BongoCat) - Cross-platform interactive desktop pet that reacts to keyboard and mouse input. `Windows · macOS · Linux`
- [OpenRage](https://github.com/ragetools/openrage) - An open-source resource editor and modding tool for Rockstar games. `Windows · macOS · Linux`
- [Windhawk](https://github.com/ramensoftware/windhawk) - Customization marketplace for Windows with community-made mods for the taskbar, Start menu and File Explorer. `Windows`
- [workbuddy-switch](https://github.com/changexbc/workbuddy-switch) - A desktop app for switching WorkBuddy/CodeBuddy accounts, with credit monitoring and auto check-in. `Windows · macOS · Linux`

## Communication

- [Aster Mail](https://github.com/Aster-Privacy/Aster-Mail) - End-to-end encrypted email client for desktop and web, built with Tauri. `Windows · macOS · Linux`
- [Halloy](https://github.com/squidowl/halloy) - An IRC client application written in Rust with an iced-based GUI. `Windows · macOS · Linux`
- [OpenWren](https://github.com/VinceGHER/openwren) - A privacy-first desktop email client for Gmail and IMAP accounts. `Windows · macOS · Linux`

## Cloud Storage

- [BucketBridge](https://github.com/anupshaw50/BucketBridge) - Desktop client for managing Amazon S3 and compatible storage, transfers, and sync. `Windows · macOS · Linux`
- [DriveCraft](https://github.com/fballiano/drivecraft) - Cross-platform app for syncing files across cloud storage services and local folders. `Windows · macOS · Linux`
- [Skykeep](https://github.com/YashwanthKamireddi/Skykeep) - iCloud Notes, Reminders, Calendar, Contacts, Drive and Photos as desktop apps for Linux and Windows. `Windows · macOS · Linux`

## Database

- [dbdiff](https://github.com/rekurt/dbdiff) - Schema comparison tool that detects drift and generates reviewable migration SQL. `Windows · macOS · Linux`
- [DBine](https://github.com/addlayer-io/dbine) - Desktop manager for SQL and NoSQL databases and cloud services. `Windows · macOS · Linux`
- [DBX](https://github.com/t8y2/dbx) - A lightweight desktop database client for MySQL, PostgreSQL, SQLite, Redis, MongoDB, DuckDB, SQL Server and other databases, with a built-in AI assistant and MCP server. `Windows · macOS · Linux`
- [qsv](https://github.com/dathere/qsv) - A fast command-line toolkit for querying, cleaning and transforming CSV data. `Windows · macOS · Linux`
- [Tabiew](https://github.com/shshemi/tabiew) - A terminal app to view and query CSV, TSV, Parquet and other tabular files with SQL. `Windows · macOS · Linux`
- [Tabularis](https://github.com/TabularisDB/tabularis) - Open-source desktop SQL workspace with built-in database drivers and plugins. `Windows · macOS · Linux`
- [Thoth](https://github.com/anitnilay20/thoth) - Desktop workspace for exploring large JSON/NDJSON files with lazy loading and JSONPath search, loading CSVs, calling REST APIs and querying PostgreSQL and MySQL, extensible with WASM plugins. `Windows · macOS · Linux`
- [Turso](https://github.com/tursodatabase/turso) - An SQLite-compatible SQL database with a command-line shell. `Windows · macOS · Linux`
- [Tusk](https://github.com/alpcanaydin/tusk) - A fast, keyboard-driven database client for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Zedis](https://github.com/vicanso/zedis) - A native Redis GUI for browsing and managing large databases. `Windows · macOS · Linux`

## Development

- [Andromeda](https://github.com/tryandromeda/andromeda) - A JavaScript and TypeScript runtime built on the Nova engine. `Windows · macOS · Linux`
- [Athas](https://github.com/athasdev/athas) - Lightweight cross-platform code editor rendered on the GPU with GPUI, with Git support, AI agents and vim keybindings. `Windows · macOS · Linux`
- [Bebok](https://github.com/henrykbrzoska/bebok) - A local-first AI coding agent with a Rust engine and Tauri desktop app, supporting any LLM provider, MCP, sub-agents, and in-browser verification. `Windows · macOS · Linux`
- [binsider](https://github.com/orhun/binsider) - Terminal UI for statically and dynamically analyzing ELF binaries. `Windows · macOS · Linux`
- [Biome](https://github.com/biomejs/biome) - A fast formatter and linter for JavaScript, TypeScript, JSON and CSS. `Windows · macOS · Linux`
- [Buck2](https://github.com/meta/buck2) - A fast, multi-language build system from Meta. `Windows · macOS · Linux`
- [dekit (mprocs)](https://github.com/pvolok/dekit) - Runs several commands in parallel and shows each one's output in its own pane. `Windows · macOS · Linux`
- [Deno](https://github.com/denoland/deno) - A secure runtime for JavaScript and TypeScript with built-in tooling. `Windows · macOS · Linux`
- [dotenv-linter](https://github.com/dotenv-linter/dotenv-linter) - A linter for .env files. `Windows · macOS · Linux`
- [dprint](https://github.com/dprint/dprint) - A pluggable code formatting platform that runs many formatters through one tool. `Windows · macOS · Linux`
- [FluxCode](https://github.com/MuaraAI/FluxCode) - A cross-platform AI code editor with an integrated agent, terminal, and Git tools. `Windows · macOS · Linux`
- [Foundry](https://github.com/foundry-rs/foundry) - A toolkit for building, testing and deploying Ethereum smart contracts. `Windows · macOS · Linux`
- [GitHalo](https://github.com/chobitsX/githalo) - A desktop Git client for managing repositories, commits, branches, and diffs. `Windows · macOS · Linux`
- [hyperfine](https://github.com/sharkdp/hyperfine) - Command-line benchmarking tool with statistical analysis over multiple runs. `Windows · macOS · Linux`
- [IDE TEA](https://github.com/fabiocmazzo/idetea) - A fast, quiet IDE written in pure Rust with iced, built for working side by side with coding agents. `Windows · macOS · Linux`
- [just](https://github.com/casey/just) - Command runner that executes project recipes defined in a justfile. `Windows · macOS · Linux`
- [Kagan](https://github.com/kagan-sh/kagan) - An AI-powered IDE with extensible coding agents and AI-built plugins. `Windows · macOS · Linux`
- [Kiri](https://github.com/libracoder/kiri) - A cross-platform container runtime that runs Docker images with Docker CLI, Compose, and buildx. `Windows · macOS · Linux`
- [kondo](https://github.com/tbillington/kondo) - Finds and cleans build artifacts and dependency folders across projects to free disk space. `Windows · macOS · Linux`
- [Lapce](https://github.com/lapce/lapce) - Lightning-fast and powerful open-source code editor written in pure Rust with GPU acceleration. `Windows · macOS · Linux`
- [Markdown Oxide](https://github.com/Feel-ix-343/markdown-oxide) - A language server for Markdown personal knowledge management, compatible with Obsidian-style notes. `Windows · macOS · Linux`
- [mask](https://github.com/jacobdeichert/mask) - A task runner whose tasks are defined in a Markdown file. `Windows · macOS · Linux`
- [mdBook](https://github.com/rust-lang/mdBook) - Builds online books from Markdown files. `Windows · macOS · Linux`
- [mirrord](https://github.com/metalbear-co/mirrord) - Runs a local process as if it were a pod in your Kubernetes cluster. `Windows · macOS · Linux`
- [mise](https://github.com/jdx/mise) - Manages dev tool versions, environment variables and project tasks. `Windows · macOS · Linux`
- [Neovide](https://github.com/neovide/neovide) - A GPU-accelerated graphical front end for Neovim with animations and smooth cursor effects. `Windows · macOS · Linux`
- [Pake](https://github.com/tw93/Pake) - A command-line tool that packages any web page into a lightweight desktop app using Tauri. `Windows · macOS · Linux`
- [pixi](https://github.com/prefix-dev/pixi) - A cross-platform package and environment manager built on the Conda ecosystem. `Windows · macOS · Linux`
- [pkgx](https://github.com/pkgxdev/pkgx) - Runs any tool on demand without installing it system-wide. `Windows · macOS · Linux`
- [PRQL](https://github.com/PRQL/prql) - A pipelined query language that compiles to SQL, with the prqlc compiler CLI. `Windows · macOS · Linux`
- [release-plz](https://github.com/release-plz/release-plz) - Automates versioning, changelogs and publishing of Rust crates through release PRs. `Windows · macOS · Linux`
- [Ruff](https://github.com/astral-sh/ruff) - A very fast Python linter and code formatter. `Windows · macOS · Linux`
- [rumdl](https://github.com/rvben/rumdl) - A fast Markdown linter and formatter. `Windows · macOS · Linux`
- [run](https://github.com/Esubaalew/run) - A universal runner and REPL for many programming languages. `Windows · macOS · Linux`
- [RustOwl](https://github.com/cordx56/rustowl) - Visualizes ownership and lifetimes in Rust code inside your editor. `Windows · macOS · Linux`
- [rustup](https://github.com/rust-lang/rustup) - The official installer and version manager for the Rust toolchain. `Windows · macOS · Linux`
- [TernaryCode](https://github.com/ilhamnadhif/ternarycode) - A native workspace for running multiple AI coding agents (Claude Code, Codex, OpenCode, Antigravity CLI) across projects with hook-backed status alerts and multi-account failover. `Windows · macOS · Linux`
- [Tokei](https://github.com/XAMPPRocky/tokei) - A command-line program that counts lines of code, comments and blanks per language. `Windows · macOS · Linux`
- [Turborepo](https://github.com/vercel/turborepo) - A high-performance build system for JavaScript and TypeScript monorepos. `Windows · macOS · Linux`
- [typos](https://github.com/crate-ci/typos) - A source code spell checker with low false positives. `Windows · macOS · Linux`
- [uv](https://github.com/astral-sh/uv) - A fast Python package and project manager that replaces pip, virtualenv and related tools. `Windows · macOS · Linux`
- [version-manager (vmr)](https://github.com/gvcgo/version-manager) - A version manager for many SDKs and languages. `Windows · macOS · Linux`
- [Wasmer](https://github.com/wasmerio/wasmer) - A WebAssembly runtime for running sandboxed apps anywhere. `Windows · macOS · Linux`
- [watchexec](https://github.com/watchexec/watchexec) - Runs commands in response to file system modifications. `Windows · macOS · Linux`
- [WSL Dashboard](https://github.com/owu/wsl-dashboard) - Graphical manager to install, list, start, stop, unregister and configure WSL distributions. `Windows`
- [Wu](https://github.com/dstrml/wu) - A lightweight native code editor with built-in AI agents. `Windows · macOS · Linux`
- [Zed](https://github.com/zed-industries/zed) - A high-performance multiplayer code editor built in Rust on the GPUI framework. `Windows · macOS · Linux`
- [zizmor](https://github.com/zizmorcore/zizmor) - A static analyzer that finds security problems in GitHub Actions workflows. `Windows · macOS · Linux`

## Finance

- [Finoinc](https://github.com/mateusfonsek/finoinc) - A private personal finance app that keeps your data in a local SQLite file. `Windows · macOS · Linux`
- [Longbridge Terminal](https://github.com/longbridge/longbridge-terminal) - A CLI for the Longbridge trading platform with real-time market data, portfolio and trading. `Windows · macOS · Linux`
- [MythManDay](https://github.com/ljl8086/mythmanday) - A local-first timesheet and billing platform for auditable man-day tracking. `Windows · macOS · Linux`
- [tickrs](https://github.com/tarkah/tickrs) - Shows real-time stock and crypto ticker charts in the terminal. `Windows · macOS · Linux`
- [Wealthfolio](https://github.com/wealthfolio/wealthfolio) - Local-first personal finance app for tracking investments, net worth and spending. `Windows · macOS · Linux`

## Notes & Writing

- [Ashlr MD](https://github.com/ashlrai/ashlr-md) - An AI-native Markdown app for macOS, Windows, and Linux with free on-device AI. `Windows · macOS · Linux`
- [Backtickle](https://github.com/masud90/backtickle) - A private Markdown editor with side-by-side writing and reading on macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Ferrite](https://github.com/OlaProeis/Ferrite) - Lightweight native text editor for Markdown, JSON, YAML and TOML files, built with egui. `Windows · macOS · Linux`
- [Knovum](https://github.com/madebyzan/knovum) - A local-first AI knowledge workspace — connect what you know, create what's next. `Windows · macOS · Linux`
- [Koru](https://github.com/koruworks/mono) - A local-first, open-source workspace for notes, docs and files on macOS and Windows. `Windows · macOS · Linux`
- [Oleafly](https://github.com/Oleafly/Oleafly) - A collaborative LaTeX and Typst editor with AI agents for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Quiet](https://github.com/s1dashu/quiet-md) - A native notes app with Markdown, databases, whiteboards, and AI agents. `Windows · macOS · Linux`
- [Rewrite](https://github.com/SamratDuttaOfficial/Rewrite) - An AI editor for rewriting and proofreading Word, LaTeX, and PDF documents. `Windows · macOS · Linux`
- [Rnote](https://github.com/flxzt/rnote) - A vector-based app for sketching and handwritten notes, made for pen input. `Windows · macOS · Linux`
- [rucola](https://github.com/Linus-Mussmaecher/rucola) - A terminal-based Markdown note manager with links, tags and statistics. `Windows · macOS · Linux`
- [SoloMD](https://github.com/zhitongblog/solomd) - Local-first Markdown editor with a bundled MCP server and bring-your-own-key support for multiple AI providers. `Windows · macOS · Linux`
- [Textus](https://github.com/CatVinci-Studio/Textus) - An AI-assisted next-generation Markdown editor. `Windows · macOS · Linux`
- [Tingo 听过](https://github.com/tancheng33/tingo) - A local Chinese meeting recorder and transcription app with source-linked minutes. `Windows · macOS · Linux`
- [Tisty](https://github.com/rgdevment/Tisty) - A local knowledge and task manager that shares long-term memory with AI coding agents. `Windows · macOS`
- [Typst](https://github.com/typst/typst) - A markup-based typesetting system and command-line compiler, intended as an alternative to LaTeX. `Windows · macOS · Linux`
- [Velotype](https://github.com/manyougz/velotype) - A native Markdown editor built with GPUI. `Windows · macOS · Linux`

## Office

- [GlideDeck](https://github.com/nirlotan/GlideDeck) - An app for zoomable, infinite-canvas presentations with PowerPoint support. `Windows · macOS`

## Productivity

- [bartib](https://github.com/nikolassv/bartib) - A command-line time tracker that logs activities to a plain text file and builds reports. `Windows · macOS · Linux`
- [ClickPulse](https://github.com/endNone/ClickPulse) - An offline keyboard and mouse activity tracker with daily stats and live counts. `Windows · macOS · Linux`
- [CookCLI](https://github.com/cooklang/cookcli) - A command-line recipe manager for Cooklang recipes with a built-in web server. `Windows · macOS · Linux`
- [Deskfolk](https://github.com/Blackman99/deskfolk) - A desktop workspace for handing off multi-step tasks to AI bots and reviewing their work. `Windows · macOS · Linux` _(Windows preview)_
- [fend](https://github.com/printfn/fend) - An arbitrary-precision calculator with unit conversion. `Windows · macOS · Linux`
- [kalker](https://github.com/PaddiM8/kalker) - A scientific calculator with math syntax, user-defined functions, complex numbers and calculus. `Windows · macOS · Linux`
- [kanzo](https://github.com/emanuele-em/kanzo) - A tiny self-hosted kanban board shared by people and AI agents. `Windows · macOS · Linux`
- [kwant](https://github.com/alexsergivan/kwant) - A self-hosted platform for coordinating AI agents as an autonomous virtual team. `Windows · macOS · Linux`
- [MyAgents](https://github.com/hAcKlyc/MyAgents) - A local-first workspace for coordinating AI agents and automating tasks across devices. `Windows · macOS`
- [Pomotroid](https://github.com/Splode/pomotroid) - Pomodoro timer with customizable themes and desktop notifications. `Windows · macOS · Linux`
- [RestGuard](https://github.com/HansTanzi/RestGuard) - A cross-platform break reminder that enforces rest with system-level overlays. `Windows · macOS · Linux`
- [tuxedo](https://github.com/webstonehq/tuxedo) - A keyboard-driven terminal UI for todo.txt task lists. `Windows · macOS · Linux`
- [Woxi](https://github.com/ad-si/Woxi) - An interpreter for the Wolfram Language, with a notebook-style desktop studio. `Windows · macOS · Linux`

## Reading & Research

- [Comic Commander](https://github.com/krocon/comic-commander-tauri) - A cross-platform comic browser and reader for CBZ, CBR, CB7, CBT, and PDF files. `Windows · macOS · Linux`
- [LightRead 轻阅](https://github.com/yzfly/LightRead) - A local-first ebook and paper reader with library management, reading progress, and annotations. `Windows · macOS · Linux`
- [Papr](https://github.com/l0ng-ai/papr) - A native RSS reader with a CLI for AI agents to read, search, and triage feeds. `Windows · macOS · Linux`
- [Saga Reader](https://github.com/sopaco/saga-reader) - An AI-powered reader that collects and summarizes internet news and feeds. `Windows · macOS`

## Input Methods

- [Espanso](https://github.com/espanso/espanso) - A cross-platform text expander that replaces typed triggers with configured snippets. `Windows · macOS · Linux`
- [微明 Glimmer](https://github.com/OpenFabrica/glimmer) - A cross-platform input method. `Windows · macOS · Linux`
- [青简 Qingjian](https://github.com/qingjian-team/qingjian) - Cross-platform pinyin input method with inline translations for language learning. `Windows`

## Graphics & Design

- [ArtCraft](https://github.com/storytold/artcraft) - A creative app for artists, designers and filmmakers that combines AI image and video tools with a 3D scene editor. `Windows · macOS · Linux`
- [AutoShade](https://github.com/skymanbp/autoshade) - An AI-assisted RAW photo developer. `Windows · macOS · Linux`
- [CADCraft](https://github.com/storytold/cadcraft) - A computer-aided design and drafting application. `Windows · macOS · Linux` _(Windows nightly builds)_
- [EffectCraft](https://github.com/storytold/effectcraft) - A motion graphics and compositing tool. `Windows · macOS · Linux` _(Windows nightly builds)_
- [Fotollection](https://github.com/hoangphi01/fotollection) - An offline app that prepares photos for printing: culling, crops to print sizes, date stamps, collage sheets, postcards, RAW develop and LUTs. `Windows · macOS · Linux`
- [Kiri](https://github.com/yuxino/kiri) - A cross-platform tool for screenshots, annotation, OCR, and region recording. `Windows · macOS · Linux`
- [LightCraft](https://github.com/storytold/lightcraft) - A non-destructive photo editor. `Windows · macOS · Linux` _(Windows nightly builds)_
- [LocalSR](https://github.com/HerRei/local-upscale) - An offline image and video enhancer for upscaling photos and reducing noise and blur. `Windows · macOS · Linux`
- [Lumerist](https://github.com/ziago/Lumerist) - A Lightroom Classic tool for quick photo adjustments using keys and mouse or trackpad gestures. `Windows · macOS`
- [oxipng](https://github.com/oxipng/oxipng) - A multithreaded lossless PNG optimizer. `Windows · macOS · Linux`
- [PhotoCraft](https://github.com/storytold/photocraft) - An image editor for layered graphics and PSD files. `Windows · macOS · Linux`
- [Photon](https://github.com/piedol/photon) - An offline screenshot, annotation, and screen recording tool for macOS and Windows. `Windows · macOS`
- [RapidRAW](https://github.com/CyberTimon/RapidRAW) - Non-destructive, GPU-accelerated RAW image editor. `Windows · macOS · Linux`
- [RAWmakase](https://github.com/pch/rawmakase) - A fast, non-destructive RAW photo developer with Lightroom-style controls. `Windows · macOS · Linux`
- [Snow Shot](https://github.com/mg-chao/snow-shot) - A screenshot and screen recording tool with annotation for Windows and macOS. `Windows · macOS · Linux`
- [VectorCraft](https://github.com/storytold/vectorcraft) - A vector illustration tool. `Windows · macOS · Linux`
- [VTracer](https://github.com/visioncortex/vtracer) - Converts raster images such as photos and pixel art into SVG vector graphics. `Windows · macOS · Linux`

## Video & Audio

- [AudioScript 声稿](https://github.com/niyongsheng/AudioScript) - Offline system-audio transcription and translation app with bilingual floating subtitles. `Windows · macOS`
- [BoxPlayer](https://github.com/gaozhangmin/boxplayer) - A cross-platform media library and player for local files, cloud drives, NAS, and media servers. `Windows · macOS · Linux`
- [Digisensus Recorder](https://github.com/Digisensus/digisensus-recorder) - A free bot-free call recorder and AI meeting notes app for Mac. `Windows · macOS` _(Windows build in a separate repo)_
- [DJI Mic Control](https://github.com/qubik89/MicControl-APP) - A cross-platform desktop app for configuring DJI wireless microphones over USB. `Windows · macOS · Linux`
- [Frame](https://github.com/66HEX/frame) - A desktop app for converting video, audio, images, and subtitles with FFmpeg. `Windows · macOS · Linux`
- [Frame Player](https://github.com/risenxxx/frame-player) - A video player for local files, links, and torrents, with casting and watch-together. `Windows · macOS`
- [Glimpse](https://github.com/glimpse-hq/Glimpse) - A privacy-focused voice dictation app that runs entirely on your device. `Windows · macOS`
- [Gyroflow](https://github.com/gyroflow/gyroflow) - Video stabilization application that uses gyroscope and accelerometer data from the camera. `Windows · macOS · Linux`
- [Limusic](https://github.com/SimoHypers/limusic) - A native desktop client for YouTube Music. `Windows · macOS · Linux`
- [mimi](https://github.com/yuxino/mimi) - Real-time system-audio subtitles and translation for videos, meetings, and games. `Windows · macOS · Linux`
- [MovieBox-TUI](https://github.com/mesamirh/MovieBox-Tui) - A terminal interface to find, download, and stream movies, TV shows, and live TV. `Windows · macOS · Linux`
- [ncspot](https://github.com/hrkfdn/ncspot) - A terminal Spotify client inspired by ncmpc. `Windows · macOS · Linux` _(Requires Spotify Premium)_
- [NexQ](https://github.com/naxhq/NexQ) - A real-time meeting transcription and AI copilot with a personal knowledge base. `Windows · macOS · Linux`
- [Nuclear](https://github.com/nukeop/nuclear) - A cross-platform music player for searching, streaming, and organizing music without ads. `Windows · macOS · Linux`
- [OpenCut](https://github.com/opencut-app/opencut) - An open-source, cross-platform video editor and CapCut alternative. `Windows · macOS · Linux`
- [openDJ](https://github.com/openwave-studio/opendj) - Open-source DJ and mixing software built with Rust. `Windows · macOS · Linux`
- [OpenScreen](https://github.com/getopenscreen/openscreen) - A desktop screen recorder for creating polished product demos and walkthroughs. `Windows · macOS · Linux`
- [Patina](https://github.com/jzbz/patina) - An mpv-based media player with Jellyfin and YouTube clients. `Windows · macOS · Linux`
- [PinePods](https://github.com/madeofpendletonwool/PinePods) - A self-hosted podcast manager with desktop clients for playing, downloading and tracking podcasts. `Windows · macOS · Linux`
- [Polaris](https://github.com/agersant/polaris) - A self-hosted music streaming server for your own collection. `Windows · Linux`
- [Sayglyph](https://github.com/DamienDrash/sayglyph) - Local push-to-talk dictation with Whisper and a local LLM for macOS, Windows and Linux, with a CLI and an MCP server. `Windows · macOS · Linux`
- [SpeakoFlow](https://github.com/AbhishekBarali/SpeakoFlow) - Cross-platform voice dictation and AI assistant with local meeting transcription. `Windows · macOS · Linux`
- [spotatui](https://github.com/LargeModGames/spotatui) - A desktop and terminal music player for Spotify, YouTube, local files, Subsonic and radio. `Windows · macOS · Linux`
- [Spotifast](https://github.com/crmne/spotifast) - A fast, lightweight native Spotify client using minimal memory. `Windows · macOS · Linux`
- [spotify-player](https://github.com/aome510/spotify-player) - Terminal Spotify player with a TUI and Spotify Connect support. `Windows · macOS · Linux`
- [termusic](https://github.com/tramhao/termusic) - A terminal music player for local files and podcasts. `Windows · macOS · Linux`
- [TypeAloud](https://github.com/hellotaotao/typealoud) - Hold-to-talk dictation for macOS and Windows that transcribes on-device with Qwen3-ASR, including mixed Chinese and English. `Windows · macOS · Linux`
- [VocalCode Community](https://github.com/wudaming00/vocalcode-community) - A local-first dictation and meeting notes tool for Windows and macOS. `Windows · macOS · Linux`
- [VoiceStudio](https://github.com/debpalash/VoiceStudio) - Open-source voice cloning, dubbing, transcription, and audiobook creation. `Windows · macOS · Linux`
- [Voltip](https://github.com/sunerpy/voltip) - Push-to-talk dictation for Windows, macOS, Linux and Android with on-device or cloud speech recognition and AI polish. `Windows · macOS · Linux`
- [ytm-rs](https://github.com/grapedjuice/ytm-rs) - Native YouTube Music desktop client written in Rust without Electron, with synced lyrics and themes. `Windows · macOS · Linux`
- [Zenith](https://github.com/tonieninja/zenith-player) - Unofficial YouTube Music desktop player with synced lyrics, a 15-band EQ and offline downloads. `Windows · macOS · Linux`

## Games

- [Arnis](https://github.com/louis-e/arnis) - Generates real-world locations in Minecraft from map data. `Windows · macOS · Linux`
- [chess-tui](https://github.com/thomas-mauran/chess-tui) - Play chess in the terminal against Stockfish, friends or on Lichess. `Windows · macOS · Linux`
- [doukutsu-rs](https://github.com/doukutsu-rs/doukutsu-rs) - A faithful open-source remake of the Cave Story engine. `Windows · macOS · Linux` _(Requires Cave Story game data)_
- [ferium](https://github.com/gorilla-devs/ferium) - A CLI for managing Minecraft mods and modpacks from Modrinth, CurseForge and GitHub. `Windows · macOS · Linux`
- [Game Save Manager](https://github.com/mcthesw/game-save-manager) - Backs up and restores PC game saves. `Windows`
- [GitType](https://github.com/unhappychoice/gittype) - A typing game that uses your own source code as practice text. `Windows · macOS · Linux`
- [Heronite](https://github.com/RafaelGoulartB/Heronite) - A game launcher that collects Steam, Epic, GOG and emulator games in one library. `Windows · Linux`
- [Rusted Ruins](https://github.com/garkimasera/rusted-ruins) - An open-world roguelike with pixel art, wilderness and ruins to explore. `Windows · Linux`
- [tetro-tui](https://github.com/Strophox/tetro-tui) - A customizable tetromino-stacking game for the terminal. `Windows · macOS · Linux`
- [Zemeroth](https://github.com/ozkriff/zemeroth) - A minimalist 2D turn-based tactical game. `Windows · macOS · Linux`

## AI & Machine Learning

- [abtop](https://github.com/graykode/abtop) - An htop-like monitor for AI coding agent sessions, tokens, context window and rate limits. `Windows · macOS · Linux`
- [Agent Usage](https://github.com/hongshuo-wang/agent-usage-desktop) - A desktop app for local usage, cost, and session analytics across AI coding agents. `Windows · macOS · Linux`
- [Agent Usage Monitor](https://github.com/valenticus/agent-usage-monitor) - A menu bar app for tracking Codex and Claude Code quotas and reset times. `Windows · macOS`
- [AgentDeck](https://github.com/mantou132/AgentDeck) - A mobile and web ACP client to remotely control Claude Code, Codex, and similar coding agents. `Windows · macOS · Linux`
- [AI Agent Launcher](https://github.com/XRSec/AI-Agent-Launcher) - A cross-platform desktop process manager for AI agents and local services. `Windows · macOS · Linux`
- [AI Canvas](https://github.com/Tenney95/AI-Canvas-tauri) - A node-based canvas for creating AI media and organizing project assets. `Windows · macOS`
- [ai-usagebar](https://github.com/akitaonrails/ai-usagebar) - A tray and status bar widget that shows usage and credits for Claude, GPT, GLM and OpenRouter plans. `Windows · macOS · Linux`
- [AIChat](https://github.com/sigoden/aichat) - An all-in-one LLM CLI with a shell assistant, chat REPL, RAG, tools and agents for many providers. `Windows · macOS · Linux`
- [AntiGravity Switch](https://github.com/anglee0323/agy-switch) - A desktop and CLI app for managing Antigravity accounts and quotas. `Windows · macOS · Linux`
- [Buzz](https://github.com/block/buzz) - A workspace where humans and agents build together, on a relay you own. `Windows · macOS · Linux`
- [CC Switch](https://github.com/farion1231/cc-switch) - A cross-platform desktop app for managing multiple AI coding assistants. `Windows · macOS · Linux`
- [Claudebar](https://github.com/gautham-v/claudebar) - A cross-platform app for viewing your Claude usage limits. `Windows · macOS`
- [Codealong](https://github.com/codealong/codealong) - A desktop app for running multiple coding agents in one window. `Windows · macOS · Linux`
- [CodeBurn](https://github.com/getagentseal/codeburn) - A local tool for tracking AI coding token usage and cost across 37 agents. `Windows · macOS · Linux`
- [Codewhale](https://github.com/codewhale-hq/Codewhale) - A coding agent for the terminal, web and desktop with multi-agent runs, MCP and plugins. `Windows · macOS · Linux`
- [Codex Quota Dot](https://github.com/Silvren/codex-quota-dot) - A lightweight floating widget for monitoring Codex CLI/Desktop quota, limits, and reset times. `Windows · macOS`
- [DIYPets](https://github.com/smresponsibilities/diypets) - A desktop pet engine with custom SVG mascots and MCP integration for coding agents. `Windows · macOS · Linux`
- [DSH Studio](https://github.com/Moresyl/dsh-studio) - A cross-platform desktop application for working with DeepSeek. `Windows · macOS · Linux`
- [Even](https://github.com/evenworkspace/even) - A cross-platform desktop workspace for people and AI agents, with a terminal and browser. `Windows · macOS · Linux`
- [Evir](https://github.com/z-Zihan/Evir) - A local-first desktop AI agent that works on local projects with visible steps and rollback. `Windows · macOS`
- [Forge](https://github.com/tailcallhq/forgecode) - An AI pair programmer in the terminal that works with Claude, GPT, Gemini and 300+ other models. `Windows · macOS · Linux`
- [Garden Desk](https://github.com/Private-Garden-Labs/garden-desk) - A free desktop agent for local files, with no account, telemetry, or cloud service. `Windows · macOS`
- [goose](https://github.com/aaif-goose/goose) - An extensible AI agent that installs, runs, edits and tests code with any LLM, as a desktop app and CLI. `Windows · macOS · Linux`
- [hcom](https://github.com/aannoo/hcom) - Lets AI coding agents in different terminals message, watch and start each other. `Windows · macOS · Linux`
- [herdr](https://github.com/herdrdev/herdr) - A terminal runtime that runs and organizes coding agents in persistent sessions and workspaces. `Windows · macOS · Linux`
- [hippoxOS](https://github.com/HippoxHQ/hippoxOS) - AI-native desktop operating system controlled through natural language. `Windows · macOS · Linux`
- [Hyperconsciousness](https://github.com/louis030195/hyperconsciousness) - Developer-alpha encrypted, append-only agent memory with a Rust CLI and MCP server, using scoped, expiring grants. `Windows · macOS · Linux`
- [Jan](https://github.com/janhq/jan) - A desktop app for running large language models locally and offline, with a chat interface. `Windows · macOS · Linux`
- [JoeBro Desktop](https://github.com/joexk1/JoeBro-Desktop) - A local-first workspace for AI coding agents and local models on Windows and Linux, with shared memory and no account. `Windows · macOS · Linux`
- [Kitter](https://github.com/what1f/kitter) - A lightweight AI skill management tool. `Windows · macOS · Linux`
- [Koharu](https://github.com/koharu-rs/koharu) - Manga translator that uses local machine-learning models for text detection, OCR, inpainting and translation. `Windows · macOS · Linux`
- [Krill](https://github.com/craftowen/krill) - Run multiple AI coding agents side by side in isolated Git worktrees with persistent sessions. `Windows · macOS`
- [Litho (deepwiki-rs)](https://github.com/sopaco/deepwiki-rs) - Generates technical documentation and AI-ready context from a codebase. `Windows · macOS`
- [littleguys](https://github.com/herval/littleguys) - A small open-source Mac app for chatting with your AI agents, WhatsApp-style. `Windows · macOS · Linux`
- [llmfit](https://github.com/AlexsJones/llmfit) - Finds which AI models and providers run well on your hardware. `Windows · macOS · Linux`
- [Margin](https://github.com/Abulkosim/margin) - Tracks Claude Code and Codex usage limits and reset times in the menu bar or system tray. `Windows · macOS`
- [Meetily](https://github.com/Zackriya-Solutions/meetily) - A meeting note taker that records and transcribes meetings on-device with Whisper or Parakeet and supports speaker diarization, without a meeting bot. `Windows · macOS · Linux`
- [Metis](https://github.com/Wholiver/metis) - An open-source AI coding agent tool. `Windows · macOS · Linux`
- [Mimir](https://github.com/currentbits/mimir) - A free app for running your AI assistants via Telegram, Slack, Discord, Signal, or desktop. `Windows · macOS · Linux`
- [models](https://github.com/reyamira/models) - A TUI and CLI for browsing AI models, benchmarks, coding agents and provider status. `Windows · macOS · Linux`
- [Octomind](https://github.com/Muvon/octomind) - An AI coding agent and runtime for the terminal, CI or a daemon, with any model and MCP. `Windows · macOS · Linux`
- [OpenHuman](https://github.com/tinyhumansai/openhuman) - An open-source agent harness with local-first memory, orchestration, and workflows. `Windows · macOS · Linux`
- [PaperPilot](https://github.com/KrushnaVardhanReddy/PaperPilot) - A local AI copilot for reading and querying documents. `Windows · macOS · Linux`
- [Pi GPUI](https://github.com/bytesbay/pi-gpui) - A native desktop GUI for the pi coding agent. `Windows · macOS · Linux`
- [PI-Desktop](https://github.com/vastsa/PI-Desktop) - A modular, local-first desktop workspace that unifies projects, agents, models, and workflows. `Windows · macOS · Linux`
- [PinkCode](https://github.com/3xian/PinkCode) - A desktop GUI for Grok Build that visualizes tasks, timelines, credits, and tokens. `Windows · macOS · Linux`
- [pixtuoid](https://github.com/pixtuoid/pixtuoid) - A pixel-art office that shows your AI coding agents at work. `Windows · macOS · Linux`
- [Platypus](https://github.com/pixelsmasher13/platypus) - A local-first notes app for meeting transcription and chatting with documents. `Windows · macOS`
- [rtk](https://github.com/rtk-ai/rtk) - A CLI proxy that compresses the output of common dev commands to cut LLM token use. `Windows · macOS · Linux`
- [Runner](https://github.com/yicheng47/runner) - A native terminal for orchestrating coding agents like Claude Code and Codex in parallel. `Windows · macOS · Linux`
- [Screenpipe](https://github.com/screenpipe/screenpipe) - Continuously records your screen locally and turns it into context for AI agents. `Windows · macOS · Linux`
- [SeshBuddy](https://github.com/huangy7/seshbuddy) - A desktop workbench and session explorer for AI coding agents. `Windows · macOS · Linux`
- [Skills Manager](https://github.com/xingkongliang/skills-manager) - A desktop app to manage and sync AI agent skills across Claude Code, Codex, Cursor and other tools. `Windows · macOS · Linux`
- [thClaws](https://github.com/thClaws/thClaws) - An AI agent harness with GUI, CLI, headless and web modes, MCP, skills and agent teams. `Windows · macOS · Linux`
- [ThinkWatch Lite](https://github.com/ThinkWatchProject/ThinkWatch-Lite) - A local AI gateway for model routing, request auditing, key redaction, and tool-call filtering. `Windows · macOS · Linux`
- [Trek](https://github.com/dokyit/Trek) - A native desktop workbench for managing and running AI coding agents in one place. `Windows · macOS · Linux`
- [Unterm](https://github.com/zhitongblog/unterm) - A cross-platform cockpit for running and managing terminal AI agents. `Windows · macOS · Linux`
- [Vagus](https://github.com/versot/Vagus) - A local-first workspace for managing AI coding agents, projects, conversations, and code changes. `Windows · macOS · Linux`
- [Vibe](https://github.com/thewh1teagle/vibe) - Offline desktop app that transcribes audio and video to text using Whisper. `Windows · macOS · Linux`
- [Wake](https://github.com/iAmCorey/Wake) - A native macOS app for organizing and searching coding agent sessions. `Windows · macOS · Linux` _(Windows beta)_
- [Waku](https://github.com/egoist/waku) - A high-performance native desktop client for managing multiple AI coding agent CLIs. `Windows · macOS · Linux`
- [webclaw](https://github.com/0xMassi/webclaw) - Local web scraping and crawling that extracts clean content for LLMs, as CLI, REST API and MCP server. `Windows · macOS · Linux`
- [Wenlan](https://github.com/wenlan-app/wenlan) - An open-source, local-first, traceable AI knowledge base for coding agents. `Windows · macOS · Linux`
- [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) - A small, autonomous AI personal assistant runtime with swappable models and tools. `Windows · macOS · Linux`
- [Zeron](https://github.com/zeronsh/zeron) - A local control plane for managing coding agents, with optional multi-device sync. `Windows · macOS · Linux`

## Contributing

Know a Rust app that runs on Windows and is missing? [Suggest an app](https://github.com/shrink-glitch/Awesome-Rust-Apps-for-Windows/issues/new?template=suggest-app.yml) or read [CONTRIBUTING.md](CONTRIBUTING.md). If this list helped you, a star helps others find it.

## Credits & licence

Source lists:

- [jaywcjlove/awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0), the original starting point.
- [rust-unofficial/awesome-rust](https://github.com/rust-unofficial/awesome-rust) (CC0 1.0), the source of many command-line tools, developer tools and games.

Thanks to the maintainers and contributors of both lists. This derived list is also released under CC0 1.0.
