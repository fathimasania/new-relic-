from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1.2)
    section.right_margin  = Inches(1.2)

# ── Helpers ───────────────────────────────────────────────────────────────────
def add_heading(text, level=1):
    p = doc.add_heading(text, level=level)
    run = p.runs[0] if p.runs else p.add_run(text)
    if level == 1:
        run.font.color.rgb = RGBColor(0x00, 0x71, 0xC5)   # New Relic blue
        run.font.size = Pt(22)
    elif level == 2:
        run.font.color.rgb = RGBColor(0x00, 0x53, 0x8A)
        run.font.size = Pt(15)
    elif level == 3:
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        run.font.size = Pt(12)
    return p

def add_para(text, bold=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    return p

def shade_row(row, hex_color="D9E1F2"):
    for cell in row.cells:
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), hex_color)
        tcPr.append(shd)

def add_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    # header row
    hdr = table.rows[0]
    shade_row(hdr, "1F497D")
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = h
        run = cell.paragraphs[0].runs[0]
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.size = Pt(10)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    # data rows
    for ri, row_data in enumerate(rows):
        row = table.add_row()
        shade_row(row, "EEF3FB" if ri % 2 == 0 else "FFFFFF")
        for ci, val in enumerate(row_data):
            cell = row.cells[ci]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(9.5)
    # column widths
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Inches(w)
    doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# TITLE PAGE
# ══════════════════════════════════════════════════════════════════════════════
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("New Relic Performance Metrics")
run.bold = True
run.font.size = Pt(28)
run.font.color.rgb = RGBColor(0x00, 0x71, 0xC5)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = sub.add_run("React Native Applications — Complete Reference Guide")
run2.font.size = Pt(14)
run2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

doc.add_paragraph()
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run("Agent: newrelic-react-native-agent v1.7.2  |  Platforms: Android & iOS").font.size = Pt(10)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
add_heading("Overview", 1)
add_para(
    "New Relic's React Native agent provides comprehensive observability for mobile applications. "
    "It captures both automatic (out-of-the-box) metrics and supports custom instrumentation for "
    "business-specific tracking. This document outlines all measurable performance metrics "
    "available on the New Relic platform for React Native applications."
)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 1. CRASH & ERROR METRICS
# ══════════════════════════════════════════════════════════════════════════════
add_heading("1. Crash & Error Metrics", 1)

add_heading("1.1 Crash Reporting", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Crash Rate",             "Percentage of sessions that ended in a crash",                       "Automatic"],
        ["Crash Count",            "Total number of crashes in a time period",                           "Automatic"],
        ["Crash-Free Sessions",    "Percentage of sessions without a crash",                             "Automatic"],
        ["Crash-Free Users",       "Percentage of unique users who did not experience a crash",          "Automatic"],
        ["Native Crash",           "Crashes originating in native code (Java, Kotlin, Swift, ObjC)",     "Automatic"],
        ["JavaScript Crash",       "Crashes originating in the JS / React Native layer",                 "Automatic"],
        ["Crash Occurrence Rate",  "Number of times a specific crash has occurred",                      "Automatic"],
    ],
    col_widths=[2.2, 3.8, 1.2]
)

add_heading("1.2 Handled Exceptions & Errors", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Handled Exception Count", "Total recorded handled errors via recordError()",         "Custom"],
        ["Error Rate by Type",      "Grouped count of errors by error class / message",        "Custom"],
        ["Error Breadcrumbs",       "Sequence of events leading up to a recorded error",       "Custom"],
        ["JS Error Stack Trace",    "Full stack trace of a JavaScript error",                  "Auto / Custom"],
    ],
    col_widths=[2.2, 3.8, 1.2]
)

add_heading("1.3 ANR — App Not Responding (Android)", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["ANR Rate",  "Percentage of sessions with an ANR event (Android only)", "Automatic"],
        ["ANR Count", "Total number of ANR events",                              "Automatic"],
    ],
    col_widths=[2.2, 3.8, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 2. NETWORK PERFORMANCE
# ══════════════════════════════════════════════════════════════════════════════
add_heading("2. Network Performance Metrics", 1)

add_heading("2.1 HTTP Request Metrics", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Request Count",                  "Total number of HTTP requests made",                          "Automatic"],
        ["Request Throughput",             "Requests per minute per endpoint",                            "Automatic"],
        ["Average Response Time",          "Mean latency for HTTP responses",                             "Automatic"],
        ["Response Time Percentiles",      "P50, P75, P90, P95, P99 response times per endpoint",        "Automatic"],
        ["Request Error Rate",             "Percentage of requests resulting in HTTP 4xx/5xx errors",     "Automatic"],
        ["Bytes Sent",                     "Total outbound payload size",                                 "Automatic"],
        ["Bytes Received",                 "Total inbound payload size",                                  "Automatic"],
        ["HTTP Status Code Distribution",  "Breakdown of responses by status code",                      "Automatic"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

add_heading("2.2 Network Error Metrics", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Network Failure Count",  "Requests that failed due to connectivity / DNS issues",          "Automatic"],
        ["Network Failure Rate",   "Percentage of requests that failed at the network level",        "Automatic"],
        ["Failed Request URLs",    "Specific URLs that are repeatedly failing",                      "Automatic"],
        ["Error Response Body",    "Captured response body for failed requests (HTTP errors)",       "Automatic"],
    ],
    col_widths=[2.2, 3.8, 1.2]
)

add_heading("2.3 Network Request Breakdown", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Requests by Domain",  "Request count and latency grouped by host",           "Automatic"],
        ["Slowest Endpoints",   "Ranked list of highest-latency API endpoints",        "Automatic"],
        ["Requests by Status",  "Count of requests grouped by HTTP status code",       "Automatic"],
    ],
    col_widths=[2.2, 3.8, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 3. INTERACTION & UI
# ══════════════════════════════════════════════════════════════════════════════
add_heading("3. Interaction & UI Performance Metrics", 1)

add_heading("3.1 Interaction Tracing", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Interaction Duration",        "Total time to complete a user interaction (e.g. screen load)",      "Automatic"],
        ["Interaction Count",           "Number of times an interaction was triggered",                      "Automatic"],
        ["Slowest Interactions",        "Ranked list of interactions with the highest duration",             "Automatic"],
        ["Method Traces",               "Breakdown of time spent in individual methods within interaction",  "Automatic"],
        ["Custom Interaction Duration", "Duration of a manually defined interaction span",                   "Custom"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

add_heading("3.2 Screen / Navigation Performance", 2)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Time-to-Interactive (TTI)",    "Time from navigation trigger to screen becoming usable",   "Custom"],
        ["Screen Load Time",             "Total time for a screen to render",                        "Custom"],
        ["Navigation Transition Time",   "Time taken for a route change to complete",                "Custom"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 4. APP LAUNCH & LIFECYCLE
# ══════════════════════════════════════════════════════════════════════════════
add_heading("4. App Launch & Lifecycle Metrics", 1)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Cold Start Time",          "Time to launch app from a fully closed state",                    "Automatic"],
        ["Warm Start Time",          "Time to resume app from background",                              "Automatic"],
        ["App Foreground Duration",  "Time the app spent in the foreground per session",                "Automatic"],
        ["App Background Duration",  "Time the app spent in the background per session",                "Automatic"],
        ["App Version",              "Version of the app currently running",                            "Automatic"],
        ["JS Bundle Load Time",      "Time taken to load and parse the JavaScript bundle",              "Automatic"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 5. SESSION & USER
# ══════════════════════════════════════════════════════════════════════════════
add_heading("5. Session & User Metrics", 1)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["Session Count",          "Total number of sessions in a time period",              "Automatic"],
        ["Session Duration",       "Average and distribution of session lengths",            "Automatic"],
        ["Sessions per User",      "Average number of sessions per unique user",             "Automatic"],
        ["Active Users",           "Number of unique users in a time period",                "Automatic"],
        ["New vs Returning Users", "Ratio of first-time vs returning users",                 "Automatic"],
        ["User ID",                "Custom identifier set via setUserId()",                  "Custom"],
        ["Session Attributes",     "Custom key-value data attached to the session",          "Custom"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 6. CUSTOM EVENTS & ATTRIBUTES
# ══════════════════════════════════════════════════════════════════════════════
add_heading("6. Custom Events & Attributes", 1)

add_heading("6.1 Custom Events", 2)
add_table(
    ["Metric", "Description", "API"],
    [
        ["Custom Event Count",      "Count of a specific custom event type",              "recordCustomEvent()"],
        ["Custom Event Attributes", "Key-value pairs attached to a custom event",         "recordCustomEvent()"],
        ["Breadcrumb Events",       "Ordered trail of events before an error / crash",    "recordBreadcrumb()"],
    ],
    col_widths=[2.2, 3.2, 1.8]
)

add_heading("6.2 Custom Attributes", 2)
add_table(
    ["Metric", "Description", "API"],
    [
        ["Session-level Attribute",  "Persistent attribute applied to all events in a session",   "setAttribute()"],
        ["Numeric Attribute",        "Custom numeric value (e.g. cart total, retry count)",       "setAttribute()"],
        ["String Attribute",         "Custom string value (e.g. user role, feature flag)",        "setAttribute()"],
        ["Remove Attribute",         "Remove a previously set attribute",                         "removeAttribute()"],
        ["Remove All Attributes",    "Clear all custom attributes",                               "removeAllAttributes()"],
    ],
    col_widths=[2.2, 3.2, 1.8]
)

# ══════════════════════════════════════════════════════════════════════════════
# 7. JAVASCRIPT RUNTIME
# ══════════════════════════════════════════════════════════════════════════════
add_heading("7. JavaScript Runtime Metrics", 1)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["JS Exception Count",      "Unhandled promise rejections and JS errors",                  "Automatic"],
        ["JS Stack Trace",          "Full trace of where a JS error originated",                   "Automatic"],
        ["JS App Version",          "React Native JS bundle version",                              "Automatic"],
        ["Console Log Capture",     "JS console logs forwarded as New Relic logs",                 "Automatic"],
        ["Promise Rejection Rate",  "Rate of unhandled promise rejections",                        "Automatic"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 8. DEVICE & ENVIRONMENT
# ══════════════════════════════════════════════════════════════════════════════
add_heading("8. Device & Environment Metrics", 1)
add_table(
    ["Metric", "Description", "Type"],
    [
        ["OS Version Distribution",    "Breakdown of users by Android / iOS version",         "Automatic"],
        ["Device Model Distribution",  "Breakdown of users by device model",                  "Automatic"],
        ["Screen Resolution",          "Device screen dimensions",                            "Automatic"],
        ["Carrier / Network Type",     "Network type (WiFi, 4G, 5G) and carrier",            "Automatic"],
        ["Locale / Region",            "User locale and geographic region",                   "Automatic"],
        ["Memory Usage",               "App memory consumption at the time of an event",      "Automatic"],
        ["Disk Usage",                 "Available vs used disk space",                        "Automatic"],
        ["Battery Level",              "Battery level at the time of a crash or event",       "Automatic"],
    ],
    col_widths=[2.4, 3.6, 1.2]
)

# ══════════════════════════════════════════════════════════════════════════════
# 9. MOBILE VITALS (KPIs)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("9. Mobile Vitals — Key Performance Indicators", 1)
add_para(
    "These are the top-level KPIs surfaced on the New Relic Mobile Summary dashboard:",
    bold=False
)
add_table(
    ["KPI", "Description"],
    [
        ["Crash Rate",           "% of sessions ending in a crash"],
        ["Crash-Free Users",     "% of users with no crashes"],
        ["HTTP Error Rate",      "% of HTTP requests returning errors"],
        ["Network Failure Rate", "% of requests failing at the network level"],
        ["ANR Rate",             "% of sessions with App Not Responding (Android)"],
        ["App Launch Time",      "Average cold start duration"],
        ["Interaction Duration", "Average time to complete user interactions"],
        ["Session Length",       "Average user session duration"],
    ],
    col_widths=[2.8, 4.4]
)

# ══════════════════════════════════════════════════════════════════════════════
# 10. CUSTOM INSTRUMENTATION APIS
# ══════════════════════════════════════════════════════════════════════════════
add_heading("10. Custom Instrumentation APIs", 1)
add_para("Use the following New Relic SDK methods to add custom measurement points in your React Native code.")
doc.add_paragraph()

api_sections = [
    ("Error & Crash Tracking", [
        ("NewRelic.recordError(error)", "Record a handled JS error with stack trace"),
        ("NewRelic.crashNow(message)",  "Force a test crash to verify crash reporting"),
    ]),
    ("Custom Events", [
        ("NewRelic.recordCustomEvent(eventType, eventName, attributes)", "Record a custom event with attributes"),
        ("NewRelic.recordBreadcrumb(name, attributes)",                  "Add a breadcrumb to the event trail"),
    ]),
    ("Custom Attributes", [
        ("NewRelic.setAttribute(name, value)",    "Set a session-level attribute"),
        ("NewRelic.removeAttribute(name)",        "Remove a specific attribute"),
        ("NewRelic.removeAllAttributes()",        "Clear all custom attributes"),
        ("NewRelic.setUserId(userId)",            "Tag the session with a user identifier"),
        ("NewRelic.setJSAppVersion(version)",     "Set the JS bundle version"),
    ]),
    ("Interaction Tracing", [
        ("const id = await NewRelic.startInteraction(name)", "Begin a custom interaction span"),
        ("NewRelic.endInteraction(id)",                      "End the custom interaction span"),
    ]),
    ("Custom Metrics", [
        ("NewRelic.recordMetric(name, category, count, totalValue, exclusiveValue, countUnit, valueUnit)",
         "Record a custom numeric metric"),
    ]),
    ("Network Instrumentation", [
        ("NewRelic.noticeHttpTransaction(url, method, statusCode, startTime, endTime, bytesSent, bytesReceived, body)",
         "Manually record an HTTP transaction"),
        ("NewRelic.noticeNetworkFailure(url, method, startTime, endTime, failure)",
         "Manually record a network failure"),
    ]),
    ("Logging", [
        ("NewRelic.log(level, message)",   "Send a log entry at a specified level"),
        ("NewRelic.logAttributes(attrs)",  "Send a log entry with custom attributes"),
    ]),
]

for section_title, apis in api_sections:
    add_heading(section_title, 3)
    add_table(
        ["Method", "Description"],
        apis,
        col_widths=[3.8, 3.4]
    )

# ══════════════════════════════════════════════════════════════════════════════
# 11. SUMMARY TABLE
# ══════════════════════════════════════════════════════════════════════════════
add_heading("11. Complete Metric Summary Table", 1)
add_table(
    ["Category", "Metric", "Auto / Custom"],
    [
        ["Crash",       "Crash Rate",                      "Auto"],
        ["Crash",       "Crash-Free Users",                "Auto"],
        ["Crash",       "JS Crash Stack Trace",            "Auto"],
        ["Crash",       "ANR Rate (Android)",              "Auto"],
        ["Error",       "Handled Exception Count",         "Custom"],
        ["Error",       "Error Breadcrumbs",               "Custom"],
        ["Network",     "Request Throughput",              "Auto"],
        ["Network",     "Average Response Time",           "Auto"],
        ["Network",     "HTTP Error Rate",                 "Auto"],
        ["Network",     "Network Failure Rate",            "Auto"],
        ["Network",     "Response Time Percentiles",       "Auto"],
        ["Network",     "Slowest Endpoints",               "Auto"],
        ["Interaction", "Interaction Duration",            "Auto"],
        ["Interaction", "Slowest Interactions",            "Auto"],
        ["Interaction", "Custom Interaction Span",         "Custom"],
        ["Launch",      "Cold Start Time",                 "Auto"],
        ["Launch",      "Warm Start Time",                 "Auto"],
        ["Launch",      "JS Bundle Load Time",             "Auto"],
        ["Session",     "Session Count",                   "Auto"],
        ["Session",     "Session Duration",                "Auto"],
        ["Session",     "Active Users",                    "Auto"],
        ["Session",     "User ID Tracking",                "Custom"],
        ["Custom",      "Custom Event Count",              "Custom"],
        ["Custom",      "Custom Attributes",               "Custom"],
        ["Custom",      "Breadcrumb Trail",                "Custom"],
        ["Custom",      "Custom Numeric Metrics",          "Custom"],
        ["JS Runtime",  "Unhandled Promise Rejections",    "Auto"],
        ["JS Runtime",  "JS App Version",                  "Auto"],
        ["Device",      "OS Version Distribution",         "Auto"],
        ["Device",      "Device Model Distribution",       "Auto"],
        ["Device",      "Network Type / Carrier",          "Auto"],
        ["Device",      "Memory Usage",                    "Auto"],
        ["Device",      "Battery Level",                   "Auto"],
    ],
    col_widths=[1.6, 3.4, 1.8]
)

# ── Save ───────────────────────────────────────────────────────────────────────
out = "/home/user/Desktop/new-relic-app/docs/NewRelic_React_Native_Metrics.docx"
doc.save(out)
print(f"Saved: {out}")
