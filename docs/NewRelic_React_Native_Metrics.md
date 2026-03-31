# New Relic Performance Metrics for React Native Applications

---

## Table of Contents

1. [Overview](#overview)
2. [Crash & Error Metrics](#1-crash--error-metrics)
3. [Network Performance Metrics](#2-network-performance-metrics)
4. [Interaction & UI Performance Metrics](#3-interaction--ui-performance-metrics)
5. [App Launch & Lifecycle Metrics](#4-app-launch--lifecycle-metrics)
6. [Session & User Metrics](#5-session--user-metrics)
7. [Custom Events & Attributes](#6-custom-events--attributes)
8. [JavaScript Runtime Metrics](#7-javascript-runtime-metrics)
9. [Device & Environment Metrics](#8-device--environment-metrics)
10. [Mobile Vitals (Key Performance Indicators)](#9-mobile-vitals-key-performance-indicators)
11. [Custom Instrumentation APIs](#10-custom-instrumentation-apis)
12. [Metric Summary Table](#11-metric-summary-table)

---

## Overview

New Relic's React Native agent (`newrelic-react-native-agent`) provides comprehensive observability for mobile applications. It captures both automatic (out-of-the-box) metrics and supports custom instrumentation for business-specific tracking. This document outlines all measurable performance metrics available on the New Relic platform for React Native applications.

**Agent Package:** `newrelic-react-native-agent`
**Supported Platforms:** Android, iOS

---

## 1. Crash & Error Metrics

### 1.1 Crash Reporting

| Metric | Description | Type |
|---|---|---|
| Crash Rate | Percentage of sessions that ended in a crash | Automatic |
| Crash Count | Total number of crashes in a time period | Automatic |
| Crash-Free Sessions | Percentage of sessions without a crash | Automatic |
| Crash-Free Users | Percentage of unique users who did not experience a crash | Automatic |
| Native Crash (Android/iOS) | Crashes originating in native code (C++, Java, Kotlin, Swift, ObjC) | Automatic |
| JavaScript Crash | Crashes originating in the JS/React Native layer | Automatic |
| Crash Occurrence Rate | Number of times a specific crash has occurred | Automatic |

### 1.2 Handled Exceptions & Errors

| Metric | Description | Type |
|---|---|---|
| Handled Exception Count | Total recorded handled errors via `recordError()` | Custom |
| Error Rate by Type | Grouped count of errors by error class/message | Custom |
| Error Breadcrumbs | Sequence of events leading up to a recorded error | Custom |
| JS Error Stack Trace | Full stack trace of a JavaScript error | Automatic / Custom |

### 1.3 ANR (App Not Responding)

| Metric | Description | Type |
|---|---|---|
| ANR Rate | Percentage of sessions with an ANR event (Android only) | Automatic |
| ANR Count | Total number of ANR events | Automatic |

---

## 2. Network Performance Metrics

### 2.1 HTTP Request Metrics

| Metric | Description | Type |
|---|---|---|
| Request Count | Total number of HTTP requests made | Automatic |
| Request Throughput | Requests per minute per endpoint | Automatic |
| Average Response Time | Mean latency for HTTP responses | Automatic |
| Response Time Percentiles | P50, P75, P90, P95, P99 response times per endpoint | Automatic |
| Request Error Rate | Percentage of requests resulting in HTTP 4xx/5xx errors | Automatic |
| Bytes Sent | Total outbound payload size | Automatic |
| Bytes Received | Total inbound payload size | Automatic |
| HTTP Status Code Distribution | Breakdown of responses by status code | Automatic |

### 2.2 Network Error Metrics

| Metric | Description | Type |
|---|---|---|
| Network Failure Count | Requests that failed due to connectivity/DNS issues | Automatic |
| Network Failure Rate | Percentage of requests that failed at the network level | Automatic |
| Failed Request URLs | Specific URLs that are repeatedly failing | Automatic |
| Error Response Body | Captured response body for failed requests (HTTP errors) | Automatic |

### 2.3 Network Request Breakdown

| Metric | Description | Type |
|---|---|---|
| Requests by Domain | Request count and latency grouped by host | Automatic |
| Slowest Endpoints | Ranked list of highest-latency API endpoints | Automatic |
| Requests by Status Code | Count of requests grouped by HTTP status | Automatic |

---

## 3. Interaction & UI Performance Metrics

### 3.1 Interaction Tracing

| Metric | Description | Type |
|---|---|---|
| Interaction Duration | Total time to complete a user interaction (e.g., screen load) | Automatic |
| Interaction Count | Number of times an interaction was triggered | Automatic |
| Slowest Interactions | Ranked list of interactions with the highest duration | Automatic |
| Method Traces | Breakdown of time spent in individual methods within an interaction | Automatic |
| Custom Interaction Duration | Duration of a manually defined interaction span | Custom |

### 3.2 Screen / Navigation Performance

| Metric | Description | Type |
|---|---|---|
| Time-to-Interactive (TTI) | Time from navigation trigger to screen becoming usable | Custom |
| Screen Load Time | Total time for a screen to render | Custom |
| Navigation Transition Time | Time taken for a route change to complete | Custom |

---

## 4. App Launch & Lifecycle Metrics

| Metric | Description | Type |
|---|---|---|
| Cold Start Time | Time to launch app from a fully closed state | Automatic |
| Warm Start Time | Time to resume app from background | Automatic |
| App Foreground Duration | Time the app spent in the foreground per session | Automatic |
| App Background Duration | Time the app spent in the background per session | Automatic |
| App Version | Version of the app currently running | Automatic |
| JS Bundle Load Time | Time taken to load and parse the JavaScript bundle | Automatic |

---

## 5. Session & User Metrics

| Metric | Description | Type |
|---|---|---|
| Session Count | Total number of sessions in a time period | Automatic |
| Session Duration | Average and distribution of session lengths | Automatic |
| Sessions per User | Average number of sessions per unique user | Automatic |
| Active Users | Number of unique users in a time period | Automatic |
| New vs Returning Users | Ratio of first-time vs returning users | Automatic |
| User ID | Custom identifier set via `setUserId()` | Custom |
| Session Attributes | Custom key-value data attached to the session | Custom |

---

## 6. Custom Events & Attributes

### 6.1 Custom Events

| Metric | Description | API |
|---|---|---|
| Custom Event Count | Count of a specific custom event type | `recordCustomEvent()` |
| Custom Event Attributes | Key-value pairs attached to a custom event | `recordCustomEvent()` |
| Breadcrumb Events | Ordered trail of events before an error/crash | `recordBreadcrumb()` |

### 6.2 Custom Attributes

| Metric | Description | API |
|---|---|---|
| Session-level Attribute | Persistent attribute applied to all events in a session | `setAttribute()` |
| Numeric Attribute | Custom numeric value (e.g., cart total, retry count) | `setAttribute()` |
| String Attribute | Custom string value (e.g., user role, feature flag) | `setAttribute()` |
| Remove Attribute | Remove a previously set attribute | `removeAttribute()` |
| Remove All Attributes | Clear all custom attributes | `removeAllAttributes()` |

---

## 7. JavaScript Runtime Metrics

| Metric | Description | Type |
|---|---|---|
| JS Exception Count | Unhandled promise rejections and JS errors | Automatic |
| JS Stack Trace | Full trace of where a JS error originated | Automatic |
| JS App Version | React Native JS bundle version | Automatic (via `setJSAppVersion()`) |
| Console Log Capture | JS console logs forwarded as New Relic logs | Automatic |
| Promise Rejection Rate | Rate of unhandled promise rejections | Automatic |

---

## 8. Device & Environment Metrics

| Metric | Description | Type |
|---|---|---|
| OS Version Distribution | Breakdown of users by Android/iOS version | Automatic |
| Device Model Distribution | Breakdown of users by device model | Automatic |
| Screen Resolution | Device screen dimensions | Automatic |
| Carrier / Network Type | Network type (WiFi, 4G, 5G) and carrier | Automatic |
| Locale / Region | User locale and geographic region | Automatic |
| Memory Usage | App memory consumption at the time of an event | Automatic |
| Disk Usage | Available vs used disk space | Automatic |
| Battery Level | Battery level at the time of a crash or event | Automatic |

---

## 9. Mobile Vitals (Key Performance Indicators)

These are the top-level KPIs surfaced on the New Relic Mobile Summary dashboard:

| KPI | Description |
|---|---|
| Crash Rate | % of sessions ending in a crash |
| Crash-Free Users | % of users with no crashes |
| HTTP Error Rate | % of HTTP requests returning errors |
| Network Failure Rate | % of requests failing at the network level |
| ANR Rate | % of sessions with App Not Responding (Android) |
| App Launch Time | Average cold start duration |
| Interaction Duration | Average time to complete user interactions |
| Session Length | Average user session duration |

---

## 10. Custom Instrumentation APIs

The following New Relic SDK methods can be used to add custom measurement points in your React Native code:

### Error & Crash Tracking
```js
NewRelic.recordError(error);
NewRelic.crashNow(message); // force a test crash
```

### Custom Events
```js
NewRelic.recordCustomEvent(eventType, eventName, attributes);
NewRelic.recordBreadcrumb(name, attributes);
```

### Custom Attributes
```js
NewRelic.setAttribute(name, value);
NewRelic.removeAttribute(name);
NewRelic.removeAllAttributes();
NewRelic.setUserId(userId);
NewRelic.setJSAppVersion(version);
```

### Interaction Tracing
```js
const id = await NewRelic.startInteraction(interactionName);
NewRelic.endInteraction(id);
```

### Custom Metrics
```js
NewRelic.recordMetric(name, category, count, totalValue, exclusiveValue, countUnit, valueUnit);
```

### Network Instrumentation
```js
NewRelic.noticeNetworkFailure(url, httpMethod, startTime, endTime, failure);
NewRelic.noticeHttpTransaction(url, httpMethod, statusCode, startTime, endTime, bytesSent, bytesReceived, responseBody);
```

### Logging
```js
NewRelic.log(level, message);
NewRelic.logAttributes(attributes);
```

---

## 11. Metric Summary Table

| Category | Metric | Auto / Custom |
|---|---|---|
| Crash | Crash Rate | Auto |
| Crash | Crash-Free Users | Auto |
| Crash | JS Crash Stack Trace | Auto |
| Crash | ANR Rate (Android) | Auto |
| Error | Handled Exception Count | Custom |
| Error | Error Breadcrumbs | Custom |
| Network | Request Throughput | Auto |
| Network | Average Response Time | Auto |
| Network | HTTP Error Rate | Auto |
| Network | Network Failure Rate | Auto |
| Network | Response Time Percentiles | Auto |
| Network | Slowest Endpoints | Auto |
| Interaction | Interaction Duration | Auto |
| Interaction | Slowest Interactions | Auto |
| Interaction | Custom Interaction Span | Custom |
| Launch | Cold Start Time | Auto |
| Launch | Warm Start Time | Auto |
| Launch | JS Bundle Load Time | Auto |
| Session | Session Count | Auto |
| Session | Session Duration | Auto |
| Session | Active Users | Auto |
| Session | User ID Tracking | Custom |
| Custom | Custom Event Count | Custom |
| Custom | Custom Attributes | Custom |
| Custom | Breadcrumb Trail | Custom |
| Custom | Custom Numeric Metrics | Custom |
| JS Runtime | Unhandled Promise Rejections | Auto |
| JS Runtime | JS App Version | Auto |
| Device | OS Version Distribution | Auto |
| Device | Device Model Distribution | Auto |
| Device | Network Type / Carrier | Auto |
| Device | Memory Usage | Auto |
| Device | Battery Level | Auto |

---

*Document generated for the `new-relic-app` React Native project.*
*Agent: `newrelic-react-native-agent` v1.7.2*
