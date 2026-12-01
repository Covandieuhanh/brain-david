import SwiftUI
import AppKit
import Quartz
import WebKit
import UniformTypeIdentifiers

// Nhóm loại tệp: mỗi đuôi thuộc đúng một nhóm. "Tất cả" gồm mọi nhóm trừ "Khác".
struct FileGroup { let name: String; let extensions: Set<String>; let icon: String; let color: Color; let inAll: Bool }

let fileGroups: [FileGroup] = [
  FileGroup(name: "Word", extensions: ["doc","docx","pages","rtf","odt"], icon: "doc.text.fill", color: .blue, inAll: true),
  FileGroup(name: "Excel", extensions: ["xls","xlsx","numbers","ods","csv"], icon: "tablecells.fill", color: .green, inAll: true),
  FileGroup(name: "Slide", extensions: ["ppt","pptx","pps","ppsx","key","odp"], icon: "rectangle.on.rectangle.angled.fill", color: .orange, inAll: true),
  FileGroup(name: "PDF", extensions: ["pdf"], icon: "doc.richtext.fill", color: .red, inAll: true),
  FileGroup(name: "Ghi chú", extensions: ["md","txt"], icon: "note.text", color: .purple, inAll: true),
  FileGroup(name: "Khác", extensions: ["html","htm","epub","json","xml"], icon: "chevron.left.forwardslash.chevron.right", color: .gray, inAll: false),
]

let documentExtensions: Set<String> = fileGroups.reduce(into: Set<String>()) { $0.formUnion($1.extensions) }
let allGroupExtensions: Set<String> = fileGroups.filter { $0.inAll }.reduce(into: Set<String>()) { $0.formUnion($1.extensions) }

func kind(_ fileExtension: String) -> (String, Color) {
  if let group = fileGroups.first(where: { $0.extensions.contains(fileExtension) }) { return (group.icon, group.color) }
  return ("doc.fill", .gray)
}

struct FileItem: Identifiable, Hashable {
  let url: URL; let date: Date
  var id: URL { url }
}

@MainActor final class Store: ObservableObject {
  static let shared = Store()
  @Published var files: [FileItem] = []
  @Published var selected: URL?
  @Published var loading = false
  @Published var filter = "Tất cả"
  @Published var searchText = ""
  // Mở thẳng vào một chế độ: open -a "Mở Tài Liệu" --args -mode "Bản in"
  @Published var mode: ViewMode = ViewMode(rawValue: UserDefaults.standard.string(forKey: "mode") ?? "") ?? .quickLook
  // Toàn màn hình: tài liệu phủ kín màn hình, ẩn danh sách tệp và thanh công cụ.
  @Published var fullScreen = false
  @Published var fullScreenHint = false
  @Published var sidebarVisibility: NavigationSplitViewVisibility = .all
  private var sidebarBeforeFullScreen: NavigationSplitViewVisibility = .all

  var mainWindow: NSWindow? {
    NSApp.windows.first { $0.styleMask.contains(.titled) && $0.isVisible && !($0 is NSPanel) }
  }
  func toggleFullScreen() { mainWindow?.toggleFullScreen(nil) }
  func didEnterFullScreen() {
    guard !fullScreen else { return }
    sidebarBeforeFullScreen = sidebarVisibility == .detailOnly ? .all : sidebarVisibility
    sidebarVisibility = .detailOnly
    fullScreen = true; fullScreenHint = true
    DispatchQueue.main.asyncAfter(deadline: .now() + 2.5) { self.fullScreenHint = false }
  }
  func didExitFullScreen() {
    guard fullScreen else { return }
    fullScreen = false; fullScreenHint = false
    // Đợi cửa sổ thu về cỡ cũ rồi mới hiện lại danh sách tệp, nếu không SwiftUI bỏ qua lệnh hiện.
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.2) { self.sidebarVisibility = self.sidebarBeforeFullScreen }
  }

  private var printModels: [URL: PrintModel] = [:]
  func printModel(_ u: URL) -> PrintModel {
    if let m = printModels[u] { return m }
    let m = PrintModel(url: u); printModels[u] = m; return m
  }
  private var editModels: [URL: EditModel] = [:]
  func editModel(_ u: URL) -> EditModel? {
    if let m = editModels[u] { return m }
    guard let m = EditModel(url: u) else { return nil }
    editModels[u] = m; return m
  }
  func didSave(_ u: URL) { printModels[u] = nil; slideModels[u] = nil }
  func saveCurrent() { if let u = selected { editModels[u]?.save() } }

  // Đang sửa dở mà rời tệp / đổi chế độ / thoát app: hỏi lưu.
  func canLeave() -> Bool {
    guard let u = selected, let m = editModels[u], m.dirty else { return true }
    let a = NSAlert()
    a.messageText = "Lưu thay đổi của \(u.lastPathComponent)?"
    a.addButton(withTitle: "Lưu"); a.addButton(withTitle: "Không lưu"); a.addButton(withTitle: "Huỷ")
    switch a.runModal() {
    case .alertFirstButtonReturn: return m.save()
    case .alertSecondButtonReturn: editModels[u] = nil; return true
    default: return false
    }
  }

  func scan() {
    loading = true
    let home = FileManager.default.homeDirectoryForCurrentUser
    let roots = ["Desktop","Documents","Downloads"].map { home.appendingPathComponent($0) }
    Task.detached {
      var out: [FileItem] = []
      let keys: [URLResourceKey] = [.contentModificationDateKey, .isRegularFileKey]
      for r in roots {
        guard let enumerator = FileManager.default.enumerator(at: r, includingPropertiesForKeys: keys,
          options: [.skipsHiddenFiles, .skipsPackageDescendants]) else { continue }
        for case let u as URL in enumerator {
          let p = u.path
          if p.contains("/node_modules/") || p.contains("/.git/") || p.contains("/Library/") { enumerator.skipDescendants(); continue }
          guard documentExtensions.contains(u.pathExtension.lowercased()) else { continue }
          let v = try? u.resourceValues(forKeys: Set(keys))
          if v?.isRegularFile == true { out.append(FileItem(url: u, date: v?.contentModificationDate ?? .distantPast)) }
          if out.count > 5000 { break }
        }
      }
      out.sort { $0.date > $1.date }; let result = out
      await MainActor.run {
        // Giữ các tệp mở từ ngoài (Open With, kéo thả) không nằm trong ba thư mục quét.
        let found = Set(result.map(\.url))
        let extra = self.files.filter { !found.contains($0.url) && !$0.url.path.hasPrefix(NSHomeDirectory() + "/Desktop") && !$0.url.path.hasPrefix(NSHomeDirectory() + "/Documents") && !$0.url.path.hasPrefix(NSHomeDirectory() + "/Downloads") }
        self.files = extra + result; self.loading = false
      }
    }
  }

  func open(_ url: URL) {
    guard canLeave() else { return }
    if !files.contains(where: { $0.url == url }) {
      files.insert(FileItem(url: url, date: Date()), at: 0)
    }
    selected = url
  }

  private var slideModels: [URL: SlideModel] = [:]
  func slideModel(_ u: URL) -> SlideModel {
    if let m = slideModels[u] { return m }
    let m = SlideModel(url: u); slideModels[u] = m; return m
  }

  func startShow(fromStart: Bool) {
    guard let u = selected, slideExtensions.contains(u.pathExtension.lowercased()) else { NSSound.beep(); return }
    slideModel(u).startShow(fromStart: fromStart)
  }

  func pickFile() {
    let p = NSOpenPanel()
    p.allowsMultipleSelection = false; p.canChooseDirectories = false
    if p.runModal() == .OK, let u = p.url { open(u) }
  }
}

// Quick Look hiện Word, Excel, Ghi chú bằng một khung web rộng cố định (khoảng 866 điểm) đặt giữa.
// Khung này phóng khung web phủ kín bề ngang và phóng chữ theo, nên cửa sổ to hay toàn màn hình thì tài liệu to theo.
final class FitQuickLookView: QLPreviewView {
  private var originalWidth: [ObjectIdentifier: CGFloat] = [:]
  private var pollTimer: Timer?

  private func findWebView(_ view: NSView) -> WKWebView? {
    if let webView = view as? WKWebView { return webView }
    for child in view.subviews { if let found = findWebView(child) { return found } }
    return nil
  }

  func fitWebContent() {
    guard let webView = findWebView(self), let container = webView.superview, container.bounds.width > 0 else { return }
    let key = ObjectIdentifier(webView)
    if originalWidth[key] == nil {
      guard webView.frame.width > 100 else { return }
      originalWidth[key] = webView.frame.width
    }
    let baseWidth = originalWidth[key]!
    let zoom = min(4, (container.bounds.width - 40) / baseWidth)
    if zoom > 1 {
      if webView.frame != container.bounds { webView.autoresizingMask = [.width, .height]; webView.frame = container.bounds }
      if abs(webView.pageZoom - zoom) > 0.01 { webView.pageZoom = zoom }
    } else if webView.pageZoom != 1 || webView.frame.width != baseWidth {
      // Khung hẹp hơn trang: trả về cỡ gốc, để Quick Look tự dàn như ban đầu.
      webView.pageZoom = 1
      webView.autoresizingMask = []
      webView.frame = NSRect(x: max(0, (container.bounds.width - baseWidth) / 2), y: 0, width: baseWidth, height: container.bounds.height)
      container.needsLayout = true
    }
  }

  // Khung web của Quick Look hiện ra chậm sau khi chọn tệp: dò lại trong sáu giây đầu.
  func startFitting() {
    pollTimer?.invalidate()
    var count = 0
    pollTimer = Timer.scheduledTimer(withTimeInterval: 0.3, repeats: true) { [weak self] timer in
      MainActor.assumeIsolated { self?.fitWebContent() }
      count += 1; if count > 20 { timer.invalidate() }
    }
  }

  override func layout() {
    super.layout()
    DispatchQueue.main.async { [weak self] in self?.fitWebContent() }
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.35) { [weak self] in self?.fitWebContent() }
  }
}

struct QuickLookView: NSViewRepresentable {
  let url: URL?
  func makeNSView(context: Context) -> FitQuickLookView {
    let v = FitQuickLookView(frame: .zero, style: .normal)!
    v.autostarts = true; return v
  }
  func updateNSView(_ v: FitQuickLookView, context: Context) {
    if (v.previewItem as? URL) != url { v.previewItem = url as NSURL?; v.startFitting() }
  }
}

struct ContentView: View {
  @ObservedObject var s = Store.shared

  let groups: [(String, Set<String>)] = [("Tất cả", allGroupExtensions)] + fileGroups.map { ($0.name, $0.extensions) }

  var shown: [FileItem] {
    let extensions = groups.first { $0.0 == s.filter }?.1 ?? allGroupExtensions
    return s.files.filter { f in
      extensions.contains(f.url.pathExtension.lowercased()) &&
      (s.searchText.isEmpty || f.url.lastPathComponent.localizedCaseInsensitiveContains(s.searchText))
    }
  }

  var body: some View {
    NavigationSplitView(columnVisibility: $s.sidebarVisibility) {
      VStack(spacing: 8) {
        Picker("", selection: $s.filter) {
          ForEach(groups, id: \.0) { Text($0.0).tag($0.0) }
        }.pickerStyle(.segmented).labelsHidden().padding(.horizontal, 8)
        List(shown, selection: Binding(get: { s.selected }, set: { n in if n != s.selected, s.canLeave() { s.selected = n } })) { f in
          let fileKind = kind(f.url.pathExtension.lowercased())
          HStack {
            Image(systemName: fileKind.0).foregroundStyle(fileKind.1).frame(width: 20)
            VStack(alignment: .leading, spacing: 2) {
              Text(f.url.lastPathComponent).lineLimit(1)
              Text(f.url.deletingLastPathComponent().path.replacingOccurrences(of: NSHomeDirectory(), with: "~"))
                .font(.caption).foregroundStyle(.secondary).lineLimit(1).truncationMode(.middle)
            }
          }.tag(f.url)
        }
        .overlay { if s.loading { ProgressView("Đang tìm tài liệu…") } }
      }
      .searchable(text: $s.searchText, placement: .sidebar, prompt: "Tìm tên file")
      .navigationSplitViewColumnWidth(min: 260, ideal: 320)
    } detail: {
      Group {
        if let u = s.selected {
          switch s.mode {
          case .quickLook:
            if slideExtensions.contains(u.pathExtension.lowercased()) {
              SlideViewer(m: s.slideModel(u)).id(u)
            } else {
              QuickLookView(url: u)
            }
          case .printLayout:
            PrintViewer(m: s.printModel(u)).id(u)
          case .edit:
            if let editModel = s.editModel(u) { EditorView(m: editModel).id(u) } else { ExternalEditPanel(url: u).id(u) }
          }
        } else {
          VStack(spacing: 12) {
            Image(systemName: "doc.viewfinder").font(.system(size: 56)).foregroundStyle(.secondary)
            Text("Chọn file bên trái, hoặc kéo thả file vào đây").foregroundStyle(.secondary)
            Button("Chọn file…") { s.pickFile() }.controlSize(.large)
          }.frame(maxWidth: .infinity, maxHeight: .infinity)
        }
      }
      .toolbar {
        ToolbarItem(placement: .principal) {
          Picker("Chế độ", selection: Binding(get: { s.mode }, set: { n in if n != s.mode, s.canLeave() { s.mode = n } })) {
            ForEach(ViewMode.allCases, id: \.self) { Text($0.rawValue).tag($0) }
          }.pickerStyle(.segmented).labelsHidden().frame(width: 280)
          .help("Xem nhanh · Bản in (từng trang như khi in) · Sửa trực tiếp")
        }
        ToolbarItemGroup {
          Button { s.toggleFullScreen() } label: { Label("Toàn màn hình", systemImage: "arrow.up.left.and.arrow.down.right") }
            .help("Xem toàn màn hình (⌃⌘F) · Esc để thoát")
          Button { s.pickFile() } label: { Label("Chọn file", systemImage: "folder") }
          Button { s.scan() } label: { Label("Làm mới", systemImage: "arrow.clockwise") }
          if s.mode == .quickLook, let u = s.selected, slideExtensions.contains(u.pathExtension.lowercased()) {
            Button { s.startShow(fromStart: false) } label: { Label("Trình chiếu", systemImage: "play.fill") }
              .help("Trình chiếu toàn màn hình (⌘↩)")
          }
          if let u = s.selected {
            Button { NSWorkspace.shared.activateFileViewerSelecting([u]) } label: { Label("Hiện trong Finder", systemImage: "magnifyingglass") }
            Button { NSWorkspace.shared.open(u) } label: { Label("Mở bằng app gốc", systemImage: "arrow.up.forward.app") }
          }
        }
      }
      .navigationTitle(s.selected?.lastPathComponent ?? "Mở Tài Liệu")
      .toolbar(s.fullScreen ? .hidden : .visible, for: .windowToolbar)
      .overlay(alignment: .top) {
        if s.fullScreenHint {
          Text("Esc hoặc ⌃⌘F để thoát toàn màn hình")
            .font(.callout).padding(.horizontal, 14).padding(.vertical, 8)
            .background(.regularMaterial, in: Capsule()).padding(.top, 16)
            .transition(.opacity)
        }
      }
      .animation(.easeInOut(duration: 0.3), value: s.fullScreenHint)
    }
    .onDrop(of: [.fileURL], isTargeted: nil) { providers in
      for p in providers {
        _ = p.loadObject(ofClass: URL.self) { u, _ in
          if let u { Task { @MainActor in Store.shared.open(u) } }
        }
      }
      return true
    }
    .onAppear { if s.files.isEmpty { s.scan() } }
    .onReceive(NotificationCenter.default.publisher(for: NSWindow.didEnterFullScreenNotification)) { _ in s.didEnterFullScreen() }
    .onReceive(NotificationCenter.default.publisher(for: NSWindow.didExitFullScreenNotification)) { _ in s.didExitFullScreen() }
    .frame(minWidth: 900, minHeight: 600)
  }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
  private var escapeMonitor: Any?
  // Esc thoát toàn màn hình; bỏ qua khi bộ gõ tiếng Việt đang ghép chữ (chữ đang gạch chân).
  func applicationDidFinishLaunching(_ notification: Notification) {
    escapeMonitor = NSEvent.addLocalMonitorForEvents(matching: .keyDown) { event in
      guard event.keyCode == 53, let window = event.window, window.styleMask.contains(.fullScreen) else { return event }
      if let textView = window.firstResponder as? NSTextView, textView.hasMarkedText() { return event }
      window.toggleFullScreen(nil)
      return nil
    }
  }
  func application(_ app: NSApplication, open urls: [URL]) {
    if let u = urls.first { Task { @MainActor in Store.shared.open(u) } }
  }
  func applicationShouldTerminate(_ sender: NSApplication) -> NSApplication.TerminateReply {
    MainActor.assumeIsolated { Store.shared.canLeave() } ? .terminateNow : .terminateCancel
  }
  func applicationShouldTerminateAfterLastWindowClosed(_ s: NSApplication) -> Bool { true }
}

@main struct DocumentViewerApp: App {
  @NSApplicationDelegateAdaptor(AppDelegate.self) var delegate
  var body: some Scene {
    WindowGroup { ContentView() }
      .commands {
        CommandGroup(replacing: .newItem) {
          Button("Mở file…") { Store.shared.pickFile() }.keyboardShortcut("o")
        }
        CommandGroup(replacing: .saveItem) {
          Button("Lưu") { Store.shared.saveCurrent() }.keyboardShortcut("s")
        }
        CommandMenu("Chế độ") {
          Button("Xem nhanh") { if Store.shared.canLeave() { Store.shared.mode = .quickLook } }.keyboardShortcut("1")
          Button("Bản in") { if Store.shared.canLeave() { Store.shared.mode = .printLayout } }.keyboardShortcut("2")
          Button("Sửa") { if Store.shared.canLeave() { Store.shared.mode = .edit } }.keyboardShortcut("3")
          Divider()
          Button("Bật hoặc tắt toàn màn hình (⌃⌘F, Esc để thoát)") { Store.shared.toggleFullScreen() }
        }
        CommandMenu("Trình chiếu") {
          Button("Trình chiếu từ slide đang xem") { Store.shared.startShow(fromStart: false) }
            .keyboardShortcut(.return, modifiers: .command)
          Button("Trình chiếu từ slide đầu") { Store.shared.startShow(fromStart: true) }
            .keyboardShortcut(.return, modifiers: [.command, .shift])
        }
      }
  }
}
