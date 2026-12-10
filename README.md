# Awesome Open-Source Rust Apps for Windows

Looking for Rust apps you can actually install on Windows? Here are <!--count-->280<!--/count--> of them: terminals, editors, media tools, system utilities, AI apps and more. Each one is open source and has a real Windows installer, package or release. Built on a Windows filter of [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps), plus many popular apps that list was missing.

[![Screenshot of the searchable site](docs/screenshot.png)](https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/)

**Browse it as a searchable site:** https://shrink-glitch.github.io/Awesome-Rust-Apps-for-Windows/

## How apps were selected

1. **Starting point.** Every app from [awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0) was checked, and only those with real Windows support were kept.
2. **Extended.** Many well-known apps that list does not cover were added, found through GitHub search, winget/Scoop/Chocolatey, other curated lists and community posts.
3. **Verified.** Each app is written in Rust, has an open-source licence, is not archived, and has real Windows support: a Windows installer (`.exe`/`.msi`), a winget/Scoop/Chocolatey package, a Windows release build, or a stated Windows platform.

Left out: macOS-only apps, apps that only *plan* Windows support or run only through WSL, source-available or non-open-source licences, and libraries or frameworks. Apps marked *beta*/*preview* have early-stage Windows builds.

Star counts are refreshed weekly by a GitHub Action, which also flags archived or missing repositories.

## Contents

- [Tools & Utilities](#tools--utilities) (137)
- [Communication](#communication) (3)
- [Cloud Storage](#cloud-storage) (3)
- [Database](#database) (7)
- [Development](#development) (20)
- [Finance](#finance) (3)
- [Notes & Writing](#notes--writing) (13)
- [Office](#office) (1)
- [Productivity](#productivity) (6)
- [Reading & Research](#reading--research) (3)
- [Input Methods](#input-methods) (3)
- [Graphics & Design](#graphics--design) (9)
- [Video & Audio](#video--audio) (26)
- [AI & Machine Learning](#ai--machine-learning) (46)

## Tools & Utilities

- [Terminals & SSH](#terminals--ssh) (25)
- [Network & Proxy](#network--proxy) (13)
- [API & Traffic Debugging](#api--traffic-debugging) (5)
- [System Monitors & Disk Tools](#system-monitors--disk-tools) (16)
- [Download Managers](#download-managers) (6)
- [Git, DevOps & Code Search](#git-devops--code-search) (13)
- [Code Editors & IDEs](#code-editors--ides) (5)
- [Browsers & Link Routing](#browsers--link-routing) (4)
- [Launchers, Docks & Clipboard](#launchers-docks--clipboard) (9)
- [Input, Remote & Device Control](#input-remote--device-control) (9)
- [File, Media & Document Tools](#file-media--document-tools) (18)
- [Notes, Tasks & Mail](#notes-tasks--mail) (8)
- [Privacy & Misc](#privacy--misc) (6)

### Terminals & SSH

- [Alacritty](https://github.com/alacritty/alacritty) - A GPU-accelerated terminal emulator focused on simplicity and performance. `Windows · macOS · Linux`
- [Atuin](https://github.com/atuinsh/atuin) - A shell history replacement that stores history in a searchable database with optional encrypted sync. `Windows · macOS · Linux`
- [buffTerm](https://github.com/shaguocgl/buff-term) - AI-powered desktop SSH manager for natural-language server management. `Windows · macOS`
- [con](https://github.com/nowledge-co/con-terminal) - A GPU-accelerated terminal emulator with a terminal-native AI harness. `Windows · macOS · Linux`
- [Herdr](https://github.com/sheprd-labs/sheprd) - A native client for viewing terminal sessions, workspaces, and agent activity. `Windows · macOS · Linux`
- [Nushell](https://github.com/nushell/nushell) - A shell that treats command output as structured data such as tables and records. `Windows · macOS · Linux`
- [Oryxis](https://github.com/wilsonglasser/oryxis) - A modern SSH client and terminal with an encrypted vault, SFTP, and port forwarding. `Windows · macOS · Linux`
- [OxideTerm](https://github.com/AnalyseDeCircuit/oxideterm) - Native terminal and remote-access client supporting SSH, Mosh, SFTP, Docker, Serial, Telnet, RDP/VNC/SPICE and tunnels, with a built-in IDE and AI/MCP integration. `Windows · macOS · Linux`
- [Pebrel](https://github.com/Kuddev/pebrel) - A GPU-accelerated terminal with SSH workspaces and first-class AI CLI workflows. `Windows · macOS · Linux`
- [psmux](https://github.com/psmux/psmux) - A native Windows terminal multiplexer compatible with tmux commands, written in Rust. `Windows`
- [Rio](https://github.com/raphamorim/rio) - A GPU-accelerated terminal emulator built on WebGPU. `Windows · macOS · Linux`
- [RSSH](https://github.com/rssh-org/rssh) - A cross-platform SSH workspace with SFTP, containers, Kubernetes, and AI-assisted operations. `Windows · macOS · Linux`
- [ShellRS](https://github.com/since2006/shell-rs) - A cross-platform SSH client with GPU-rendered UI, host management, SFTP, and port forwarding. `Windows · macOS · Linux`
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

- [Clash of Rust](https://github.com/Fu021/Clash-of-Rust) - A cross-platform Mihomo proxy client for desktop and Android. `Windows · macOS · Linux`
- [Clash Verge](https://github.com/clash-verge-rev/clash-verge-rev) - A cross-platform Clash Meta GUI client for Windows, macOS, and Linux. `Windows · macOS · Linux`
- [Crossbow](https://github.com/Richard-Zhang1019/Crossbow) - A desktop proxy client for macOS and Windows with Mihomo and sing-box support. `Windows · macOS · Linux`
- [EasyTier](https://github.com/EasyTier/EasyTier) - Decentralized mesh VPN with WireGuard support, with CLI and GUI clients. `Windows · macOS · Linux`
- [gping](https://github.com/orf/gping) - Ping tool that plots latency to hosts as a live terminal graph. `Windows · macOS · Linux`
- [kftray](https://github.com/hcavarsan/kftray) - Manager for kubectl port-forwards and reverse tunnels to expose local services, with GUI and TUI. `Windows · macOS · Linux`
- [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) - The VPN client app for the Mullvad VPN service, with a daemon and CLI written in Rust. `Windows · macOS · Linux`
- [RustNet](https://github.com/domcyrus/rustnet) - A terminal tool that shows which applications are making network connections, with per-process traffic and connection state. `Windows · macOS · Linux`
- [Sniffnet](https://github.com/GyulyVGC/sniffnet) - A cross-platform app to comfortably monitor your network traffic. `Windows · macOS · Linux`
- [Trippy](https://github.com/fujiapple852/trippy) - A network diagnostic tool combining traceroute and ping in a terminal UI. `Windows · macOS · Linux`
- [Whilo Trace](https://github.com/Whilo-Labs/whilo-trace) - Network diagnostic tool for tracing routes and monitoring latency and packet loss. `Windows · macOS · Linux`
- [Zephyr](https://github.com/Juwan-Hwang/Zephyr) - A cross-platform Mihomo (Clash Meta) desktop proxy client. `Windows · macOS · Linux`
- [Zond](https://github.com/zond-rs/zond) - Network scanner for discovering hosts, ports, services, and patched distro vulnerabilities. `Windows · macOS · Linux`

### API & Traffic Debugging

- [ATAC](https://github.com/Julien-cpsn/ATAC) - A terminal-based API client similar to Postman. `Windows · macOS · Linux`
- [Cyber API](https://github.com/vicanso/cyberapi) - A native desktop client for sending and debugging API requests. `Windows · macOS · Linux`
- [Librium](https://github.com/Daloshka/Librium) - A desktop HTTP, HTTPS, and WebSocket inspector with request history. `Windows · macOS · Linux`
- [ProxyCrab](https://github.com/Yricky/proxycrab) - An HTTP/HTTPS traffic inspector and debugger with Lua scripting and session sharing. `Windows · macOS · Linux`
- [Yaak](https://github.com/mountain-loop/yaak) - A desktop API client for REST, GraphQL, WebSocket, SSE, and gRPC. `Windows · macOS · Linux`

### System Monitors & Disk Tools

- [Argus](https://github.com/Ray-lea/Argus) - A task manager for Windows built with Rust and GPUI. `Windows`
- [bottom](https://github.com/ClementTsang/bottom) - A terminal-based process and system resource monitor with graphs. `Windows · macOS · Linux`
- [cleaner](https://github.com/vyrti/cleaner) - Disk space usage analyzer and cleaner in the style of ncdu. `Windows · macOS · Linux`
- [Czkawka / Krokiet](https://github.com/qarmin/czkawka) - A tool that finds duplicate files, empty folders, similar images and other redundant files, with GUI and CLI front ends. `Windows · macOS · Linux`
- [disktree](https://github.com/tobi/disktree) - A disk usage visualizer that renders nested rectangles sized by actual space. `Windows · macOS · Linux`
- [dua](https://github.com/Byron/dua-cli) - Interactive terminal tool to view disk space usage and delete unwanted data. `Windows · macOS · Linux`
- [dust](https://github.com/bootandy/dust) - Disk usage tool, a more intuitive du with a directory tree and bar chart. `Windows · macOS · Linux`
- [Ebb](https://github.com/ege-arhan/ebb) - Cross-platform disk cleaner with AI-assisted cleanup plans; it never deletes files without approval. `Windows · macOS · Linux`
- [FlashTester](https://github.com/Dissimilis/FlashTester) - Tests USB drives, SD cards, and disks for fake capacity, data loss, and speed. `Windows · Linux`
- [MangoDisk](https://github.com/harry0703/MangoDisk) - Disk cleanup, storage analysis, and privacy protection for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [NeoHtop](https://github.com/Abdenasser/neohtop) - A lightweight cross-platform system monitor with process management. `Windows · macOS · Linux`
- [rigtop](https://github.com/akivajp/rigtop) - System monitor for workstations, laptops and NAS, with TUI and GUI. `Windows · macOS · Linux`
- [Rscoop](https://github.com/AmarBego/Rscoop) - Graphical front end for the Scoop package manager on Windows. `Windows`
- [SquirrelDisk](https://github.com/adileo/squirreldisk) - A fast, cross-platform disk space analyzer with safe cleanup. `Windows · macOS · Linux`
- [TMOP](https://github.com/tekikaito/tmop) - A cross-platform task manager and hardware performance monitor for Windows, Linux, and macOS. `Windows · macOS · Linux`
- [TreeMap](https://github.com/Prithvi-Web/TreeMap-Disk-Visualizer) - A cross-platform disk space visualizer with charts, treemap views, and file cleanup. `Windows · macOS · Linux`

### Download Managers

- [FluxDown](https://github.com/zerx-lab/FluxDown) - Multi-protocol downloader for HTTP, BitTorrent, ED2K, and streaming. `Windows · macOS · Linux`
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
- [GitScry](https://github.com/WodenJay/GitScry) - Turns local Git history into a searchable memory of how a codebase evolved. `Windows · macOS · Linux`
- [gitui](https://github.com/gitui-org/gitui) - A terminal UI for Git with staging, commits, branches, and diff viewing. `Windows · macOS · Linux`
- [JET.Pilot](https://github.com/unxsist/jet-pilot) - A native desktop client for managing Kubernetes clusters and cloud accounts. `Windows · macOS · Linux`
- [Jujutsu (jj)](https://github.com/jj-vcs/jj) - A Git-compatible version control system with a working-copy-as-commit model and automatic rebasing. `Windows · macOS · Linux`
- [ripgrep](https://github.com/BurntSushi/ripgrep) - A line-oriented recursive search tool that applies regex patterns while respecting gitignore rules. `Windows · macOS · Linux`
- [sfsu](https://github.com/winpax/sfsu) - Fast command-line implementation of Scoop package manager commands. `Windows`
- [StoneSVN](https://github.com/firzen/StoneSVN) - A cross-platform SVN client for reviewing changes and managing partial commits. `Windows · macOS · Linux`

### Code Editors & IDEs

- [Edit](https://github.com/microsoft/edit) - A simple terminal text editor from Microsoft. `Windows · macOS · Linux`
- [Helix](https://github.com/helix-editor/helix) - A modal text editor written in Rust, inspired by Kakoune and Neovim, with built-in LSP and tree-sitter support. `Windows · macOS · Linux`
- [OpenIDEA](https://github.com/l0ng-ai/openidea) - An IntelliJ-style IDE for editing and managing code projects. `Windows · macOS · Linux`
- [SideX](https://github.com/Sidenai/sidex) - A lightweight, cross-platform VS Code alternative. `Windows · macOS · Linux`
- [Wu](https://github.com/dstrml/wu) - A fast, lightweight native code editor focused on core editing. `Windows · macOS · Linux`

### Browsers & Link Routing

- [Donut Browser](https://github.com/donutbrowser/donutbrowser) - A cross-platform browser for managing isolated profiles and accounts. `Windows · macOS · Linux`
- [LinkUnbound](https://github.com/rgdevment/LinkUnbound) - A browser picker that routes links by site, app, or browser profile. `Windows · macOS · Linux`
- [MDowser](https://github.com/MDowser/MDowser) - A fast, lightweight, cross-platform browser for Markdown sites over HTTPS and local files, rendered natively without a webview or JavaScript execution. `Windows · macOS · Linux`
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
- [OpenLogi](https://github.com/AprilNEA/OpenLogi) - Open-source Logitech mouse configurator for buttons, DPI, and SmartShift. `Windows · macOS · Linux`
- [OpenTypeless](https://github.com/tover0314-w/opentypeless) - A cross-platform desktop tool for global AI voice input. `Windows · macOS · Linux`
- [RustDesk](https://github.com/rustdesk/rustdesk) - An open-source remote desktop application that works as an alternative to TeamViewer and AnyDesk, with self-hosting support. `Windows · macOS · Linux`

### File, Media & Document Tools

- [Arke](https://github.com/Koimsurai/Arke) - A file explorer for Windows built with Rust and GPUI. `Windows`
- [bat](https://github.com/sharkdp/bat) - A cat clone with syntax highlighting and git integration. `Windows · macOS · Linux`
- [broot](https://github.com/Canop/broot) - Terminal file manager for navigating directory trees with fuzzy search. `Windows · macOS · Linux`
- [EdenExplorer](https://github.com/mtucciarone/EdenExplorer) - A Windows 11 file explorer written in Rust as a replacement for File Explorer. `Windows`
- [eza](https://github.com/eza-community/eza) - A modern replacement for the ls command with colours, icons and git status integration. `Windows · macOS · Linux`
- [fd](https://github.com/sharkdp/fd) - A fast and user-friendly alternative to the find command. `Windows · macOS · Linux`
- [flipfile](https://github.com/wcksnrdn/flipfile) - A desktop file converter for images, PDFs, Office documents, and media. `Windows · macOS · Linux`
- [Flying Carpet](https://github.com/spieglt/FlyingCarpet) - File transfer between Android, iOS, Linux, macOS and Windows over ad hoc WiFi without network infrastructure. `Windows · macOS · Linux`
- [Lap](https://github.com/julyx10/lap) - Local photo manager with AI search and media support. `Windows · macOS · Linux`
- [Ludusavi](https://github.com/mtkennerly/ludusavi) - Backup tool for PC game saves with GUI and CLI. `Windows · macOS · Linux`
- [MetaClean](https://github.com/Moresyl/metaclean) - A local tool that removes private metadata from files before sharing. `Windows · macOS · Linux`
- [ouch](https://github.com/ouch-org/ouch) - Command-line tool for compressing and decompressing files in many archive formats. `Windows · macOS · Linux`
- [Panoply](https://github.com/anzal1/panoply) - An offline file toolkit for PDFs, images, video, audio, OCR, and ID photos. `Windows · macOS · Linux`
- [Ruffle](https://github.com/ruffle-rs/ruffle) - An Adobe Flash Player emulator with a desktop application and browser extension. `Windows · macOS · Linux`
- [RustyFiles](https://github.com/gelenmedya/rustyfiles) - File manager for Windows and macOS with tabs, dual panes, archives as folders and quick previews. `Windows · macOS`
- [Spacedrive](https://github.com/spacedriveapp/spacedrive) - A file explorer built on a virtual distributed filesystem that indexes and manages files across devices and locations. `Windows · macOS · Linux`
- [uutils coreutils](https://github.com/uutils/coreutils) - Cross-platform Rust rewrite of the GNU coreutils command-line utilities. `Windows · macOS · Linux`
- [Yazi](https://github.com/sxyazi/yazi) - A terminal file manager based on async I/O with image preview and plugin support. `Windows · macOS · Linux`

### Notes, Tasks & Mail

- [Brink](https://github.com/StepanBlaha/Brink) - A screen-edge notch keeping Notion pages and tasks one hover away. `Windows · macOS`
- [DayApp](https://github.com/faraz-35/dayapp) - A native today list with auto-journaling that logs every action you take. `Windows · macOS · Linux`
- [Flectar Mail](https://github.com/flectar/mail) - Offline-first mail, calendar, and contacts client. `Windows · macOS · Linux`
- [Folyn](https://github.com/linyimin0812/folyn) - A local-first knowledge workspace supporting markdown, whiteboard, ER diagrams, and plugins. `Windows · macOS`
- [Markview](https://github.com/szdytom/markview) - A fast, native Markdown reader with publication-quality typography that renders math, code and tables without a browser or WebView. `Windows · macOS · Linux`
- [PinkDown](https://github.com/3xian/PinkDown) - A native split-pane Markdown editor and reader with instant startup. `Windows · macOS`
- [todofy](https://github.com/salarzeidanlou/todofy) - Task manager with smart lists, recurring tasks, Pomodoro, reminders, and tray support. `Windows · macOS · Linux`
- [VisiGrid](https://github.com/VisiGrid/VisiGrid) - A fast, keyboard-first, local-only spreadsheet with a shared CLI formula engine. `Windows · macOS · Linux`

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
- [Tabularis](https://github.com/TabularisDB/tabularis) - Open-source desktop SQL workspace with built-in database drivers and plugins. `Windows · macOS · Linux`
- [Thoth](https://github.com/anitnilay20/thoth) - Desktop workspace for exploring large JSON/NDJSON files with lazy loading and JSONPath search, loading CSVs, calling REST APIs and querying PostgreSQL and MySQL, extensible with WASM plugins. `Windows · macOS · Linux`
- [Tusk](https://github.com/alpcanaydin/tusk) - A fast, keyboard-driven database client for macOS, Windows, and Linux. `Windows · macOS · Linux`
- [Zedis](https://github.com/vicanso/zedis) - A native Redis GUI for browsing and managing large databases. `Windows · macOS · Linux`

## Development

- [Athas](https://github.com/athasdev/athas) - Lightweight cross-platform code editor rendered on the GPU with GPUI, with Git support, AI agents and vim keybindings. `Windows · macOS · Linux`
- [Bebok](https://github.com/henrykbrzoska/bebok) - A local-first AI coding agent with a Rust engine and Tauri desktop app, supporting any LLM provider, MCP, sub-agents, and in-browser verification. `Windows · macOS · Linux`
- [binsider](https://github.com/orhun/binsider) - Terminal UI for statically and dynamically analyzing ELF binaries. `Windows · macOS · Linux`
- [FluxCode](https://github.com/MuaraAI/FluxCode) - A cross-platform AI code editor with an integrated agent, terminal, and Git tools. `Windows · macOS · Linux`
- [GitHalo](https://github.com/chobitsX/githalo) - A desktop Git client for managing repositories, commits, branches, and diffs. `Windows · macOS · Linux`
- [hyperfine](https://github.com/sharkdp/hyperfine) - Command-line benchmarking tool with statistical analysis over multiple runs. `Windows · macOS · Linux`
- [IDE TEA](https://github.com/fabiocmazzo/idetea) - A fast, quiet IDE written in pure Rust with iced, built for working side by side with coding agents. `Windows · macOS · Linux`
- [just](https://github.com/casey/just) - Command runner that executes project recipes defined in a justfile. `Windows · macOS · Linux`
- [Kagan](https://github.com/kagan-sh/kagan) - An AI-powered IDE with extensible coding agents and AI-built plugins. `Windows · macOS · Linux`
- [Kiri](https://github.com/libracoder/kiri) - A cross-platform container runtime that runs Docker images with Docker CLI, Compose, and buildx. `Windows · macOS · Linux`
- [Lapce](https://github.com/lapce/lapce) - Lightning-fast and powerful open-source code editor written in pure Rust with GPU acceleration. `Windows · macOS · Linux`
- [Neovide](https://github.com/neovide/neovide) - A GPU-accelerated graphical front end for Neovim with animations and smooth cursor effects. `Windows · macOS · Linux`
- [Pake](https://github.com/tw93/Pake) - A command-line tool that packages any web page into a lightweight desktop app using Tauri. `Windows · macOS · Linux`
- [TernaryCode](https://github.com/ilhamnadhif/ternarycode) - A native workspace for running multiple AI coding agents (Claude Code, Codex, OpenCode, Antigravity CLI) across projects with hook-backed status alerts and multi-account failover. `Windows · macOS · Linux`
- [Tokei](https://github.com/XAMPPRocky/tokei) - A command-line program that counts lines of code, comments and blanks per language. `Windows · macOS · Linux`
- [uv](https://github.com/astral-sh/uv) - A fast Python package and project manager that replaces pip, virtualenv and related tools. `Windows · macOS · Linux`
- [watchexec](https://github.com/watchexec/watchexec) - Runs commands in response to file system modifications. `Windows · macOS · Linux`
- [WSL Dashboard](https://github.com/owu/wsl-dashboard) - Graphical manager to install, list, start, stop, unregister and configure WSL distributions. `Windows`
- [Wu](https://github.com/dstrml/wu) - A lightweight native code editor with built-in AI agents. `Windows · macOS · Linux`
- [Zed](https://github.com/zed-industries/zed) - A high-performance multiplayer code editor built in Rust on the GPUI framework. `Windows · macOS · Linux`

## Finance

- [Finoinc](https://github.com/mateusfonsek/finoinc) - A private personal finance app that keeps your data in a local SQLite file. `Windows · macOS · Linux`
- [MythManDay](https://github.com/ljl8086/mythmanday) - A local-first timesheet and billing platform for auditable man-day tracking. `Windows · macOS · Linux`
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
- [SoloMD](https://github.com/zhitongblog/solomd) - Local-first Markdown editor with a bundled MCP server and bring-your-own-key support for multiple AI providers. `Windows · macOS · Linux`
- [Textus](https://github.com/CatVinci-Studio/Textus) - An AI-assisted next-generation Markdown editor. `Windows · macOS · Linux`
- [Tingo 听过](https://github.com/tancheng33/tingo) - A local Chinese meeting recorder and transcription app with source-linked minutes. `Windows · macOS · Linux`
- [Tisty](https://github.com/rgdevment/Tisty) - A local knowledge and task manager that shares long-term memory with AI coding agents. `Windows · macOS`
- [Typst](https://github.com/typst/typst) - A markup-based typesetting system and command-line compiler, intended as an alternative to LaTeX. `Windows · macOS · Linux`

## Office

- [GlideDeck](https://github.com/nirlotan/GlideDeck) - An app for zoomable, infinite-canvas presentations with PowerPoint support. `Windows · macOS`

## Productivity

- [ClickPulse](https://github.com/endNone/ClickPulse) - An offline keyboard and mouse activity tracker with daily stats and live counts. `Windows · macOS · Linux`
- [Deskfolk](https://github.com/Blackman99/deskfolk) - A desktop workspace for handing off multi-step tasks to AI bots and reviewing their work. `Windows · macOS · Linux` _(Windows preview)_
- [kwant](https://github.com/alexsergivan/kwant) - A self-hosted platform for coordinating AI agents as an autonomous virtual team. `Windows · macOS · Linux`
- [MyAgents](https://github.com/hAcKlyc/MyAgents) - A local-first workspace for coordinating AI agents and automating tasks across devices. `Windows · macOS`
- [Pomotroid](https://github.com/Splode/pomotroid) - Pomodoro timer with customizable themes and desktop notifications. `Windows · macOS · Linux`
- [RestGuard](https://github.com/HansTanzi/RestGuard) - A cross-platform break reminder that enforces rest with system-level overlays. `Windows · macOS · Linux`

## Reading & Research

- [Comic Commander](https://github.com/krocon/comic-commander-tauri) - A cross-platform comic browser and reader for CBZ, CBR, CB7, CBT, and PDF files. `Windows · macOS · Linux`
- [LightRead 轻阅](https://github.com/yzfly/LightRead) - A local-first ebook and paper reader with library management, reading progress, and annotations. `Windows · macOS · Linux`
- [Papr](https://github.com/l0ng-ai/papr) - A native RSS reader with a CLI for AI agents to read, search, and triage feeds. `Windows · macOS · Linux`

## Input Methods

- [Espanso](https://github.com/espanso/espanso) - A cross-platform text expander that replaces typed triggers with configured snippets. `Windows · macOS · Linux`
- [微明 Glimmer](https://github.com/OpenFabrica/glimmer) - A cross-platform input method. `Windows · macOS · Linux`
- [青简 Qingjian](https://github.com/qingjian-team/qingjian) - Cross-platform pinyin input method with inline translations for language learning. `Windows`

## Graphics & Design

- [Fotollection](https://github.com/hoangphi01/fotollection) - An offline app that prepares photos for printing: culling, crops to print sizes, date stamps, collage sheets, postcards, RAW develop and LUTs. `Windows · macOS · Linux`
- [Kiri](https://github.com/yuxino/kiri) - A cross-platform tool for screenshots, annotation, OCR, and region recording. `Windows · macOS · Linux`
- [LocalSR](https://github.com/HerRei/local-upscale) - An offline image and video enhancer for upscaling photos and reducing noise and blur. `Windows · macOS · Linux`
- [Lumerist](https://github.com/ziago/Lumerist) - A Lightroom Classic tool for quick photo adjustments using keys and mouse or trackpad gestures. `Windows · macOS`
- [PhotoCraft](https://github.com/storytold/photocraft) - An image editor for layered graphics and PSD files. `Windows · macOS · Linux`
- [Photon](https://github.com/piedol/photon) - An offline screenshot, annotation, and screen recording tool for macOS and Windows. `Windows · macOS`
- [RapidRAW](https://github.com/CyberTimon/RapidRAW) - Non-destructive, GPU-accelerated RAW image editor. `Windows · macOS · Linux`
- [RAWmakase](https://github.com/pch/rawmakase) - A fast, non-destructive RAW photo developer with Lightroom-style controls. `Windows · macOS · Linux`
- [Snow Shot](https://github.com/mg-chao/snow-shot) - A screenshot and screen recording tool with annotation for Windows and macOS. `Windows · macOS · Linux`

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
- [NexQ](https://github.com/naxhq/NexQ) - A real-time meeting transcription and AI copilot with a personal knowledge base. `Windows · macOS · Linux`
- [Nuclear](https://github.com/nukeop/nuclear) - A cross-platform music player for searching, streaming, and organizing music without ads. `Windows · macOS · Linux`
- [OpenCut](https://github.com/opencut-app/opencut) - An open-source, cross-platform video editor and CapCut alternative. `Windows · macOS · Linux`
- [openDJ](https://github.com/openwave-studio/opendj) - Open-source DJ and mixing software built with Rust. `Windows · macOS · Linux`
- [OpenScreen](https://github.com/getopenscreen/openscreen) - A desktop screen recorder for creating polished product demos and walkthroughs. `Windows · macOS · Linux`
- [Sayglyph](https://github.com/DamienDrash/sayglyph) - Local push-to-talk dictation with Whisper and a local LLM for macOS, Windows and Linux, with a CLI and an MCP server. `Windows · macOS · Linux`
- [SpeakoFlow](https://github.com/AbhishekBarali/SpeakoFlow) - Cross-platform voice dictation and AI assistant with local meeting transcription. `Windows · macOS · Linux`
- [Spotifast](https://github.com/crmne/spotifast) - A fast, lightweight native Spotify client using minimal memory. `Windows · macOS · Linux`
- [spotify-player](https://github.com/aome510/spotify-player) - Terminal Spotify player with a TUI and Spotify Connect support. `Windows · macOS · Linux`
- [TypeAloud](https://github.com/hellotaotao/typealoud) - Hold-to-talk dictation for macOS and Windows that transcribes on-device with Qwen3-ASR, including mixed Chinese and English. `Windows · macOS · Linux`
- [VocalCode Community](https://github.com/wudaming00/vocalcode-community) - A local-first dictation and meeting notes tool for Windows and macOS. `Windows · macOS · Linux`
- [VoiceStudio](https://github.com/debpalash/VoiceStudio) - Open-source voice cloning, dubbing, transcription, and audiobook creation. `Windows · macOS · Linux`
- [Voltip](https://github.com/sunerpy/voltip) - Push-to-talk dictation for Windows, macOS, Linux and Android with on-device or cloud speech recognition and AI polish. `Windows · macOS · Linux`
- [ytm-rs](https://github.com/grapedjuice/ytm-rs) - Native YouTube Music desktop client written in Rust without Electron, with synced lyrics and themes. `Windows · macOS · Linux`
- [Zenith](https://github.com/tonieninja/zenith-player) - Unofficial YouTube Music desktop player with synced lyrics, a 15-band EQ and offline downloads. `Windows · macOS · Linux`

## AI & Machine Learning

- [Agent Usage](https://github.com/hongshuo-wang/agent-usage-desktop) - A desktop app for local usage, cost, and session analytics across AI coding agents. `Windows · macOS · Linux`
- [Agent Usage Monitor](https://github.com/valenticus/agent-usage-monitor) - A menu bar app for tracking Codex and Claude Code quotas and reset times. `Windows · macOS`
- [AgentDeck](https://github.com/mantou132/AgentDeck) - A mobile and web ACP client to remotely control Claude Code, Codex, and similar coding agents. `Windows · macOS · Linux`
- [AI Agent Launcher](https://github.com/XRSec/AI-Agent-Launcher) - A cross-platform desktop process manager for AI agents and local services. `Windows · macOS · Linux`
- [AI Canvas](https://github.com/Tenney95/AI-Canvas-tauri) - A node-based canvas for creating AI media and organizing project assets. `Windows · macOS`
- [AntiGravity Switch](https://github.com/anglee0323/agy-switch) - A desktop and CLI app for managing Antigravity accounts and quotas. `Windows · macOS · Linux`
- [Buzz](https://github.com/block/buzz) - A workspace where humans and agents build together, on a relay you own. `Windows · macOS · Linux`
- [CC Switch](https://github.com/farion1231/cc-switch) - A cross-platform desktop app for managing multiple AI coding assistants. `Windows · macOS · Linux`
- [Claudebar](https://github.com/gautham-v/claudebar) - A cross-platform app for viewing your Claude usage limits. `Windows · macOS`
- [Codealong](https://github.com/codealong/codealong) - A desktop app for running multiple coding agents in one window. `Windows · macOS · Linux`
- [CodeBurn](https://github.com/getagentseal/codeburn) - A local tool for tracking AI coding token usage and cost across 37 agents. `Windows · macOS · Linux`
- [Codex Quota Dot](https://github.com/Silvren/codex-quota-dot) - A lightweight floating widget for monitoring Codex CLI/Desktop quota, limits, and reset times. `Windows · macOS`
- [DIYPets](https://github.com/smresponsibilities/diypets) - A desktop pet engine with custom SVG mascots and MCP integration for coding agents. `Windows · macOS · Linux`
- [DSH Studio](https://github.com/Moresyl/dsh-studio) - A cross-platform desktop application for working with DeepSeek. `Windows · macOS · Linux`
- [Even](https://github.com/evenworkspace/even) - A cross-platform desktop workspace for people and AI agents, with a terminal and browser. `Windows · macOS · Linux`
- [Evir](https://github.com/z-Zihan/Evir) - A local-first desktop AI agent that works on local projects with visible steps and rollback. `Windows · macOS`
- [Garden Desk](https://github.com/Private-Garden-Labs/garden-desk) - A free desktop agent for local files, with no account, telemetry, or cloud service. `Windows · macOS`
- [hippoxOS](https://github.com/HippoxHQ/hippoxOS) - AI-native desktop operating system controlled through natural language. `Windows · macOS · Linux`
- [Hyperconsciousness](https://github.com/louis030195/hyperconsciousness) - Developer-alpha encrypted, append-only agent memory with a Rust CLI and MCP server, using scoped, expiring grants. `Windows · macOS · Linux`
- [Jan](https://github.com/janhq/jan) - A desktop app for running large language models locally and offline, with a chat interface. `Windows · macOS · Linux`
- [JoeBro Desktop](https://github.com/joexk1/JoeBro-Desktop) - A local-first workspace for AI coding agents and local models on Windows and Linux, with shared memory and no account. `Windows · macOS · Linux`
- [Kitter](https://github.com/what1f/kitter) - A lightweight AI skill management tool. `Windows · macOS · Linux`
- [Koharu](https://github.com/koharu-rs/koharu) - Manga translator that uses local machine-learning models for text detection, OCR, inpainting and translation. `Windows · macOS · Linux`
- [Krill](https://github.com/craftowen/krill) - Run multiple AI coding agents side by side in isolated Git worktrees with persistent sessions. `Windows · macOS`
- [littleguys](https://github.com/herval/littleguys) - A small open-source Mac app for chatting with your AI agents, WhatsApp-style. `Windows · macOS · Linux`
- [Margin](https://github.com/Abulkosim/margin) - Tracks Claude Code and Codex usage limits and reset times in the menu bar or system tray. `Windows · macOS`
- [Meetily](https://github.com/Zackriya-Solutions/meetily) - A meeting note taker that records and transcribes meetings on-device with Whisper or Parakeet and supports speaker diarization, without a meeting bot. `Windows · macOS · Linux`
- [Metis](https://github.com/Wholiver/metis) - An open-source AI coding agent tool. `Windows · macOS · Linux`
- [Mimir](https://github.com/currentbits/mimir) - A free app for running your AI assistants via Telegram, Slack, Discord, Signal, or desktop. `Windows · macOS · Linux`
- [OpenHuman](https://github.com/tinyhumansai/openhuman) - An open-source agent harness with local-first memory, orchestration, and workflows. `Windows · macOS · Linux`
- [Pi GPUI](https://github.com/bytesbay/pi-gpui) - A native desktop GUI for the pi coding agent. `Windows · macOS · Linux`
- [PI-Desktop](https://github.com/vastsa/PI-Desktop) - A modular, local-first desktop workspace that unifies projects, agents, models, and workflows. `Windows · macOS · Linux`
- [PinkCode](https://github.com/3xian/PinkCode) - A desktop GUI for Grok Build that visualizes tasks, timelines, credits, and tokens. `Windows · macOS · Linux`
- [Platypus](https://github.com/pixelsmasher13/platypus) - A local-first notes app for meeting transcription and chatting with documents. `Windows · macOS`
- [Runner](https://github.com/yicheng47/runner) - A native terminal for orchestrating coding agents like Claude Code and Codex in parallel. `Windows · macOS · Linux`
- [Screenpipe](https://github.com/screenpipe/screenpipe) - Continuously records your screen locally and turns it into context for AI agents. `Windows · macOS · Linux`
- [SeshBuddy](https://github.com/huangy7/seshbuddy) - A desktop workbench and session explorer for AI coding agents. `Windows · macOS · Linux`
- [ThinkWatch Lite](https://github.com/ThinkWatchProject/ThinkWatch-Lite) - A local AI gateway for model routing, request auditing, key redaction, and tool-call filtering. `Windows · macOS · Linux`
- [Trek](https://github.com/dokyit/Trek) - A native desktop workbench for managing and running AI coding agents in one place. `Windows · macOS · Linux`
- [Unterm](https://github.com/zhitongblog/unterm) - A cross-platform cockpit for running and managing terminal AI agents. `Windows · macOS · Linux`
- [Vagus](https://github.com/versot/Vagus) - A local-first workspace for managing AI coding agents, projects, conversations, and code changes. `Windows · macOS · Linux`
- [Vibe](https://github.com/thewh1teagle/vibe) - Offline desktop app that transcribes audio and video to text using Whisper. `Windows · macOS · Linux`
- [Wake](https://github.com/iAmCorey/Wake) - A native macOS app for organizing and searching coding agent sessions. `Windows · macOS · Linux` _(Windows beta)_
- [Waku](https://github.com/egoist/waku) - A high-performance native desktop client for managing multiple AI coding agent CLIs. `Windows · macOS · Linux`
- [Wenlan](https://github.com/wenlan-app/wenlan) - An open-source, local-first, traceable AI knowledge base for coding agents. `Windows · macOS · Linux`
- [Zeron](https://github.com/zeronsh/zeron) - A local control plane for managing coding agents, with optional multi-device sync. `Windows · macOS · Linux`

## Contributing

Know a Rust app that runs on Windows and is missing? [Suggest an app](https://github.com/shrink-glitch/Awesome-Rust-Apps-for-Windows/issues/new?template=suggest-app.yml) or read [CONTRIBUTING.md](CONTRIBUTING.md). If this list helped you, a star helps others find it.

## Credits & licence

Source list: [jaywcjlove/awesome-rust-apps](https://github.com/jaywcjlove/awesome-rust-apps) (CC0 1.0). This derived list is also released under CC0 1.0.
