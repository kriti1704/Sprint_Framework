"""Performance reporting helpers for UI and API timing metrics."""

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

import allure

REPORT_DIR = Path("reports")
TREND_FILE = REPORT_DIR / "performance_trend.csv"


def ensure_report_dir():
    """Create the performance report directory and CSV file if missing."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    if not TREND_FILE.exists():
        with TREND_FILE.open("w", newline="", encoding="utf-8") as report_file:
            writer = csv.writer(report_file)
            writer.writerow([
                "timestamp",
                "test_name",
                "metric_type",
                "target",
                "duration_seconds",
                "status",
                "details"
            ])
    return TREND_FILE


def log_trend(test_name, metric_type, target, duration, status="ok", details=""):
    """Append a performance metric row and attach it to the Allure report."""
    ensure_report_dir()
    timestamp = datetime.now(timezone.utc).isoformat()
    row = [timestamp, test_name, metric_type, target, f"{duration:.4f}", status, details]
    with TREND_FILE.open("a", newline="", encoding="utf-8") as report_file:
        writer = csv.writer(report_file)
        writer.writerow(row)

    summary = {
        "timestamp": timestamp,
        "test_name": test_name,
        "metric_type": metric_type,
        "target": target,
        "duration_seconds": duration,
        "status": status,
        "details": details,
    }
    allure.attach(
        json.dumps(summary, indent=2),
        name=f"Performance metric: {test_name} - {metric_type}",
        attachment_type=allure.attachment_type.JSON,
    )


def attach_trend_report():
    if TREND_FILE.exists():
        allure.attach.file(
            str(TREND_FILE),
            name="Performance Trend Report",
            attachment_type=allure.attachment_type.CSV,
        )


def get_ui_navigation_timings(driver):
    script = """
    const entries = window.performance.getEntriesByType('navigation');
    if (entries.length) {
        const nav = entries[0];
        return {
            navigation_start: nav.startTime,
            dom_content_loaded: nav.domContentLoadedEventEnd,
            dom_interactive: nav.domInteractive,
            load_event: nav.loadEventEnd,
            response_start: nav.responseStart,
            response_end: nav.responseEnd,
        };
    }
    const t = window.performance.timing;
    return {
        navigation_start: 0,
        dom_content_loaded: t.domContentLoadedEventEnd - t.navigationStart,
        dom_interactive: t.domInteractive - t.navigationStart,
        load_event: t.loadEventEnd - t.navigationStart,
        response_start: t.responseStart - t.navigationStart,
        response_end: t.responseEnd - t.navigationStart,
    };
    """
    return driver.execute_script(script)


def attach_ui_timings(test_name, target, timings):
    summary = {
        "test_name": test_name,
        "target": target,
        "timings": timings,
    }
    allure.attach(
        json.dumps(summary, indent=2),
        name=f"UI timing: {test_name} - {target}",
        attachment_type=allure.attachment_type.JSON,
    )


def report_ui_navigation(driver, test_name, target):
    timings = get_ui_navigation_timings(driver)
    attach_ui_timings(test_name, target, timings)

    duration = timings.get("load_event") or 0
    status = "ok" if duration < 3000 else "slow"
    details = f"dom_content_loaded={timings.get('dom_content_loaded')}ms, dom_interactive={timings.get('dom_interactive')}ms"
    log_trend(test_name, "ui_navigation", target, duration / 1000.0, status, details)
    return timings