import Cocoa
let url = URL(fileURLWithPath: CommandLine.arguments[1])
let config = NSWorkspace.OpenConfiguration()
config.activates = false
config.addsToRecentItems = false
config.arguments = [CommandLine.arguments[2]]
config.environment = ["HOME":CommandLine.arguments[3], "TMPDIR":CommandLine.arguments[4], "AGENT_DESKTOP_FIXTURE_NO_ACTIVATE":"1"]
NSWorkspace.shared.openApplication(at: url, configuration: config) { app, error in
    if let app { print("pid=\(app.processIdentifier) active=\(app.isActive)"); exit(0) }
    fputs(String(describing:error)+"\n",stderr);exit(1)
}
RunLoop.main.run()
