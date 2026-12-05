#import <AppKit/AppKit.h>
@interface FixtureController : NSObject
@property NSTextField *draft;
@property NSTextField *status;
@property NSInteger count;
@property NSString *resultPath;
- (void)save:(id)sender;
@end
@implementation FixtureController
- (void)save:(id)sender {
    self.count += 1;
    self.status.stringValue = [NSString stringWithFormat:@"Saved %ld: %@", (long)self.count, self.draft.stringValue];
    NSDictionary *record = @{@"count": @(self.count), @"draft": self.draft.stringValue};
    [[NSJSONSerialization dataWithJSONObject:record options:NSJSONWritingPrettyPrinted error:nil]
        writeToFile:self.resultPath atomically:YES];
    NSAccessibilityPostNotification(self.status, NSAccessibilityValueChangedNotification);
}
@end
int main(int argc, const char *argv[]) { @autoreleasepool {
    if (argc != 2) return 2;
    NSApplication *app = NSApplication.sharedApplication;
    [app setActivationPolicy:NSApplicationActivationPolicyAccessory];
    app.appearance = [NSAppearance appearanceNamed:NSAppearanceNameAqua];
    FixtureController *c = [FixtureController new];
    c.resultPath = [NSString stringWithUTF8String:argv[1]];
    NSWindow *w = [[NSWindow alloc] initWithContentRect:NSMakeRect(40,40,440,220)
        styleMask:NSWindowStyleMaskTitled backing:NSBackingStoreBuffered defer:NO];
    w.title = @"Fieldbook Native Fixture";
    w.releasedWhenClosed = NO;
    c.draft = [[NSTextField alloc] initWithFrame:NSMakeRect(24,140,390,28)];
    c.draft.stringValue = @"synthetic draft";
    [c.draft setAccessibilityLabel:@"Draft"];
    NSButton *save = [NSButton buttonWithTitle:@"Save fixture" target:c action:@selector(save:)];
    save.frame = NSMakeRect(24,90,160,32);
    c.status = [NSTextField labelWithString:@"Waiting"];
    c.status.frame = NSMakeRect(24,40,390,28);
    [c.status setAccessibilityLabel:@"Save status"];
    [w.contentView addSubview:c.draft];
    [w.contentView addSubview:save];
    [w.contentView addSubview:c.status];
    [w orderBack:nil];
    NSLog(@"READY pid=%d", getpid());
    [app run];
} }
