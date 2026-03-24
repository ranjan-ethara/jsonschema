"""
A benchmark which measures the import time of jsonschema
"""
import subprocess
import sys

def import_time(loops):
    pass
if __name__ == '__main__':
    from pyperf import Runner
    runner = Runner()
    runner.bench_time_func('Import time (cumulative)', import_time)