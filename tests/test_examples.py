#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Tests for documentation plotting examples."""

import os
import runpy
import unittest
from unittest.mock import patch

import matplotlib

matplotlib.use('Agg')


class TestExamples(unittest.TestCase):
    """Verify 2D plotting examples run without descartes."""

    def _run_example(self, filename):
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        script_path = os.path.join(repo_root, 'examples', filename)
        with patch('matplotlib.pyplot.show'):
            runpy.run_path(script_path, run_name='__main__')

    def test_plot_simple_example(self):
        """The simple plotting example should execute cleanly."""
        self._run_example('plot_simple.py')

    def test_plot_optimizedalpha_example(self):
        """The optimized alpha plotting example should execute cleanly."""
        self._run_example('plot_optimizedalpha.py')
