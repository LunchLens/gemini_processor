import cv2
from PIL import Image

def iter_frames():
	vc = cv2.VideoCapture("video.mp4")
	if vc.isOpened(): # try to get the first frame
		rval, frame = vc.read()
	else:
		rval = False
	while rval:
		frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
		imMain = Image.fromarray(frame)
		yield imMain
		rval, frame = vc.read()

import numpy
frames = iter_frames()
ref = next(frames)

print(ref.width,ref.height)
SLIT_LENGTH = 10000
slit = Image.new("RGB",(1280,SLIT_LENGTH))
i = 0

SIZE = 15
LOOKAHEAD = 2
lastarray = numpy.array(ref.crop([0,720-SIZE-LOOKAHEAD,1280,720-SIZE-LOOKAHEAD+1]).getdata(0))
cooldown = 0
for frame in (frames):
	if i>=SLIT_LENGTH: break
	cooldown = max(0,cooldown-1)
	cropped = frame.crop([0,720-SIZE,1280,720]).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
	array = numpy.array(frame.crop([0,720-SIZE-LOOKAHEAD,1280,720-SIZE-LOOKAHEAD+1]).getdata(0))
	diff = numpy.sum(numpy.square(array-lastarray))
	lastarray = array
	if diff>90000: cooldown = 10
	if cooldown:
		slit.paste(cropped,(0,i))
		i+=SIZE
		print(i,"/",SLIT_LENGTH,end="\r")


slit.save("img.png")