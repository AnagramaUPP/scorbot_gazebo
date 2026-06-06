#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

import matplotlib.pyplot as plt


class CartesianTrackingPlotter(Node):

    def __init__(self):
        super().__init__('cartesian_tracking_plotter')

        self.yd = []
        self.zd = []

        self.yr = []
        self.zr = []

        self.create_subscription(
            Float64MultiArray,
            '/scorbot/cartesian_tracking',
            self.tracking_callback,
            10
        )

        plt.ion()

        self.fig, self.ax = plt.subplots()

        self.line_desired, = self.ax.plot([], [], label='Deseada')
        self.line_real, = self.ax.plot([], [], label='Real')

        self.ax.set_xlabel('Y [m]')
        self.ax.set_ylabel('Z [m]')
        self.ax.set_title('Tracking cartesiano del efector final')
        self.ax.grid(True)
        self.ax.legend()
        self.ax.axis('equal')

    def tracking_callback(self, msg):

        if len(msg.data) < 6:
            return

        xd = msg.data[0]
        yd = msg.data[1]
        zd = msg.data[2]

        xr = msg.data[3]
        yr = msg.data[4]
        zr = msg.data[5]

        self.yd.append(yd)
        self.zd.append(zd)

        self.yr.append(yr)
        self.zr.append(zr)

        self.line_desired.set_xdata(self.yd)
        self.line_desired.set_ydata(self.zd)

        self.line_real.set_xdata(self.yr)
        self.line_real.set_ydata(self.zr)

        self.ax.relim()
        self.ax.autoscale_view()

        plt.pause(0.001)


def main(args=None):
    rclpy.init(args=args)
    node = CartesianTrackingPlotter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()