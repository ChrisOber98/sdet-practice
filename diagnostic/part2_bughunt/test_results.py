import pytest

from results import TestResult, TestRun


def test_add_valid_status():
    test_run = TestRun("TEST")
    test_result = TestResult("TEST_1", "passed", 60.0)

    test_run.add(test_result)

    assert len(test_run.results) >= 1


def test_add_invalid_status_raises_valueerror():
    test_run = TestRun("TEST")
    test_result = TestResult("TEST_1", "invalid_status", 60.0)

    with pytest.raises(ValueError):
        test_run.add(test_result)


def test_summary_return():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 60.0)
    test_result_failed = TestResult("TEST_1", "failed", 60.0)
    test_result_skipped = TestResult("TEST_1", "skipped", 60.0)
    test_result_error = TestResult("TEST_1", "error", 60.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    # idk how to test this tbh this is as far as i got


def test_pass_rate():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 60.0)
    test_result_failed = TestResult("TEST_1", "failed", 60.0)
    test_result_skipped = TestResult("TEST_1", "skipped", 60.0)
    test_result_error = TestResult("TEST_1", "error", 60.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    rate = test_run.pass_rate()

    assert rate == 33.33


def test_slowest():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 12.0)
    test_result_failed = TestResult("TEST_1", "failed", 13.0)
    test_result_skipped = TestResult("TEST_1", "skipped", 14.0)
    test_result_error = TestResult("TEST_1", "error", 15.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    slowest = test_run.slowest(1)

    assert slowest == test_result_passed


def test_failures():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 12.0)
    test_result_failed = TestResult("TEST_1", "failed", 13.0)
    test_result_skipped = TestResult("TEST_1", "skipped", 14.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)

    failed = test_run.failures()

    assert failed == test_result_failed
