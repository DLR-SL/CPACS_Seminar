# Solution: a fourth point at eta = 0.6 between the 2nd and the 3rd point,
# placed further aft (xsi = 0.5) so that the reference line gets a kink
my_points = list(point_list)
my_points.insert(2, (0.6, 0.5, 0.5, point_list[0][3]))

my_abs_points = [get_abs_pnt(*point) for point in my_points]
show_wing(reference_points=my_abs_points, reference_edges=make_edges(my_abs_points), view="top")
