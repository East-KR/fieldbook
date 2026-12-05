#import <Foundation/Foundation.h>
#import <ApplicationServices/ApplicationServices.h>
int main(int argc,const char *argv[]) { @autoreleasepool {
    if (argc != 2) return 2;
    pid_t pid = (pid_t)strtol(argv[1],NULL,10);
    AXUIElementRef app = AXUIElementCreateApplication(pid);
    CFTypeRef windows = NULL;
    AXError error = AXUIElementCopyAttributeValue(app,kAXWindowsAttribute,&windows);
    NSMutableDictionary *out = [@{@"trusted":@(AXIsProcessTrusted()),@"AXWindows_error":@(error)} mutableCopy];
    NSMutableArray *rows = [NSMutableArray new];
    if (error == kAXErrorSuccess && windows && CFGetTypeID(windows)==CFArrayGetTypeID()) {
        for (id item in (__bridge NSArray *)windows) {
            AXUIElementRef window = (__bridge AXUIElementRef)item;
            CFTypeRef role = NULL;
            AXError e = AXUIElementCopyAttributeValue(window,kAXRoleAttribute,&role);
            [rows addObject:@{@"role_error":@(e),@"role":role?(__bridge id)role:@"",@"same_as_application":@(CFEqual(app,window))}];
            if (role) CFRelease(role);
        }
    }
    out[@"windows"]=rows;
    NSData *data=[NSJSONSerialization dataWithJSONObject:out options:NSJSONWritingPrettyPrinted error:nil];
    fwrite(data.bytes,1,data.length,stdout);putchar('\n');
    if(windows)CFRelease(windows);CFRelease(app);
} }
