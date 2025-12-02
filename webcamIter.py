import cv2
from PIL import Image
from cv2_enumerate_cameras import enumerate_cameras

def iter_frames():
	ind = None
	for camera_info in enumerate_cameras():
		if camera_info.name == "USB 2.0 Camera": ind = camera_info.index

	assert(ind)

	vc = cv2.VideoCapture(ind)
	if vc.isOpened(): # try to get the first frame
		rval, frame = vc.read()
	else:
		rval = False
	while rval:
		frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
		imMain = Image.fromarray(frame)
		yield imMain
		rval, frame = vc.read()