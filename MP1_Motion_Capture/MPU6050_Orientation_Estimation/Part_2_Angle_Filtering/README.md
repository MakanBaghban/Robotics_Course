# Part 2: Angle Filtering

A complementary filter (0.98 / 0.02) and a Kalman filter are applied to the DMP angles and gyroscope rates, and compared with the unfiltered angles. The filtered signals are smoother but lag behind.

![Filter comparison, first test](Images/Filter_Comparison_1.jpg)

![Filter comparison, second test](Images/Filter_Comparison_2.jpg)

Demo videos: [complementary filter](Videos/Filters-Comp.mp4), [Kalman filter](Videos/Filters-Kalman.mp4)

The sketch also requires the [Kalman filter](https://github.com/TKJElectronics/KalmanFilter) library.
