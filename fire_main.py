import argparse
import os

ap = argparse.ArgumentParser()
ap.add_argument("-a", "--area", type=int, default=500, help="minimum contour area size")
args = vars(ap.parse_args())

# Always use camera input
python_str = 'sudo python fire_det.py -a {}'.format(args["area"])

print(python_str)
os.system(python_str)
