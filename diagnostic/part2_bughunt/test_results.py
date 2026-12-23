import pytest

from results import TestResult, TestRun


def test_add_valid_status():
    test_run = TestRun("TEST")
    test_result = TestResult("TEST_1", "passed", 60.0)

    test_run.add(test_result)

    assert len(test_run.results) == 1


def test_add_invalid_status_raises_valueerror():
    test_run = TestRun("TEST")
    test_result = TestResult("TEST_1", "invalid_status", 60.0)

    with pytest.raises(ValueError):
        test_run.add(test_result)


def test_summary_return():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 60.0)
    test_result_failed = TestResult("TEST_2", "failed", 60.0)
    test_result_skipped = TestResult("TEST_3", "skipped", 60.0)
    test_result_error = TestResult("TEST_4", "error", 60.0)

    expected_result = {"passed": 1, "failed": 1, "skipped": 1, "error": 1}

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    assert test_run.summary() == expected_result


def test_summary_includes_zero_count():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 60.0)
    test_result_failed = TestResult("TEST_2", "failed", 60.0)

    expected_result = {"passed": 1, "failed": 1, "skipped": 0, "error": 0}

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)

    assert test_run.summary() == expected_result


def test_pass_rate():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 60.0)
    test_result_failed = TestResult("TEST_2", "failed", 60.0)
    test_result_skipped = TestResult("TEST_3", "skipped", 60.0)
    test_result_error = TestResult("TEST_4", "error", 60.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    rate = test_run.pass_rate()

    assert rate == 33.33


def test_slowest():
    test_run = TestRun("TEST")
    test_result_passed_slowest = TestResult("TEST_1", "passed", 24.0)
    test_result_passed_fastest = TestResult("TEST_2", "passed", 12.0)

    test_run.add(test_result_passed_fastest)
    test_run.add(test_result_passed_slowest)

    slowest = test_run.slowest(1)

    assert slowest == [test_result_passed_slowest]


def test_failures():
    test_run = TestRun("TEST")
    test_result_passed = TestResult("TEST_1", "passed", 12.0)
    test_result_failed = TestResult("TEST_2", "failed", 13.0)
    test_result_skipped = TestResult("TEST_3", "skipped", 14.0)
    test_result_error = TestResult("TEST_4", "error", 14.0)

    test_run.add(test_result_passed)
    test_run.add(test_result_failed)
    test_run.add(test_result_skipped)
    test_run.add(test_result_error)

    failed = test_run.failures()

    assert failed == [test_result_failed, test_result_error]


def test_pass_rate_no_results():
    test_run = TestRun("TEST")

    rate = test_run.pass_rate()

    assert rate == 0.0


def test_pass_rate_only_skipped_results():
    test_run = TestRun("TEST")
    test_result_skipped_1 = TestResult("TEST_1", "skipped", 12.0)
    test_result_skipped_2 = TestResult("TEST_2", "skipped", 13.0)
    test_result_skipped_3 = TestResult("TEST_3", "skipped", 14.0)

    test_run.add(test_result_skipped_1)
    test_run.add(test_result_skipped_2)
    test_run.add(test_result_skipped_3)

    rate = test_run.pass_rate()

    assert rate == 0.0
