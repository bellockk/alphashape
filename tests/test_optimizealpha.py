#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Tests for `alphashape` package."""


import unittest
from unittest.mock import patch

from shapely.geometry import MultiPoint

from alphashape import alphashape, optimizealpha


class TestOptimizeAlapha(unittest.TestCase):
    """Tests for `alphashape` package."""

    def setUp(self):
        """Set up test fixtures, if any."""

    def tearDown(self):
        """Tear down test fixtures, if any."""

    def test_given_a_point_return_a_point(self):
        """
        Given a point, the alphashape function should return the same point
        """
        alpha = optimizealpha(
            [(0., 0.), (0., 1.), (1., 1.), (1., 0.),
             (0.5, 0.25), (0.5, 0.75), (0.25, 0.5), (0.75, 0.5)])
        assert alpha > 3. and alpha < 3.5

    def test_reach_max_iterations(self):
        """
        Given a non-trivial set of points, a non-trivial interval of possible
        alpha values and allowing only 2 iterations, the optimizealpha function
        should reach max_iterations and return 0
        """
        with self.assertWarns(Warning):
            alpha = optimizealpha(
                [(0., 0.), (0., 1.), (1., 1.), (1., 0.),
                 (0.5, 0.25), (0.5, 0.75), (0.25, 0.5), (0.75, 0.5)],
                max_iterations=2, lower=0.0, upper=1000.0)
        self.assertEqual(alpha, 0.0)

    def test_multipoint_input(self):
        """
        Passing a shapely MultiPoint to optimizealpha and alphashape should
        work under Shapely 2.x.
        """
        points_2d = [
            (0., 0.), (0., 1.), (1., 1.), (1., 0.),
            (0.5, 0.25), (0.5, 0.75), (0.25, 0.5), (0.75, 0.5)]
        mp = MultiPoint(points_2d)

        alpha = optimizealpha(mp)
        self.assertGreater(alpha, 3.)
        self.assertLess(alpha, 3.5)

        self.assertTrue(alphashape(mp).equals(alphashape(points_2d)))
        self.assertTrue(alphashape(mp, 2.0).equals(alphashape(points_2d, 2.0)))
        self.assertTrue(alphashape(mp, 0.0).equals(alphashape(points_2d, 0.0)))
        self.assertTrue(
            alphashape(MultiPoint(points_2d[:3])).equals(
                alphashape(points_2d[:3])))

    def test_zero_alpha_from_optimizealpha_returns_convex_hull(self):
        """
        If optimizealpha returns 0.0, alphashape should return the convex hull
        instead of raising ZeroDivisionError.
        """
        points_2d = [
            (0., 0.), (0., 1.), (1., 1.), (1., 0.),
            (0.5, 0.25), (0.5, 0.75), (0.25, 0.5), (0.75, 0.5)]
        with patch('alphashape.optimizealpha.optimizealpha', return_value=0.0):
            result = alphashape(points_2d)
        self.assertTrue(result.equals(alphashape(points_2d, 0.0)))
