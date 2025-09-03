import re


class StepTimeExtractor:

    def __init__(self, log_file_path: str):
        self.log_file_path = log_file_path
        self.step_times = []

    def parse_log(self):
        step_time_pattern = re.compile(r"Step \d+ time: ([\d.]+)s")
        with open(self.log_file_path, "r") as file:
            for line in file:
                match = step_time_pattern.search(line)
                if match:
                    self.step_times.append(float(match.group(1)))

    def get_reference_step_time(self) -> float:
        if not self.step_times:
            self.parse_log()
        return sum(self.step_times) / len(self.step_times) if self.step_times else 0.0

    def get_total_steps(self) -> int:
        if not self.step_times:
            self.parse_log()
        return len(self.step_times)