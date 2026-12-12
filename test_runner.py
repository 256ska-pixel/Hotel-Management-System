import json
import os
import time
import unittest


class JSONTestResult(unittest.TextTestResult):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.results = {'passed': [], 'failed': []}

    def _extract_error_message(self, err, test):
        lines = self._exc_info_to_string(err, test).strip().splitlines()
        return lines[-1] if lines else 'Unknown error'

    def addSuccess(self, test):
        super().addSuccess(test)
        self.results['passed'].append(
            {'status': 'success', 'test_scenario_name': test._testMethodName}
        )

    def addError(self, test, err):
        super().addError(test, err)
        self.results['failed'].append({
            'status': 'error',
            'test_scenario_name': test._testMethodName,
            'message': self._extract_error_message(err, test),
        })

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.results['failed'].append({
            'status': 'failure',
            'test_scenario_name': test._testMethodName,
            'message': self._extract_error_message(err, test),
        })

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.results['failed'].append({
            'status': 'skip',
            'test_scenario_name': test._testMethodName,
            'message': reason,
        })


class JSONTestRunner(unittest.TextTestRunner):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

def run_tests():
    artifacts_path = '/config/workspace/common'
    os.makedirs(artifacts_path, exist_ok=True)

    test_files = [
        'test_add_room.py',
        'test_booking_room.py',
        'test_booking_controller.py',
        'test_rooms_controller.py',
    ]

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    for test_file in test_files:
        suite.addTests(loader.discover(start_dir='tests', pattern=test_file))

    runner = JSONTestRunner(verbosity=2, resultclass=JSONTestResult)
    start_time = time.time()
    result = runner.run(suite)
    end_time = time.time()

    structure_data = {
        'results': result.results,
        'time_taken': round(end_time - start_time, 3),
    }

    file_path = os.path.join(
        artifacts_path, 'python-test-json-test-runner.json'
    )
    with open(file_path, 'w') as structure_json_output_file:
        json.dump(structure_data, structure_json_output_file, indent=2)

if __name__ == '__main__':
    run_tests()