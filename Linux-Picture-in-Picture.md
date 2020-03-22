I needed a picture-in-picture camera feed, the outer picture pointing at my (paper) notebook, the "in-picture" picture pointing at my face. Here is how to do it (tested in Ubuntu LTS; YMMV).


* Assume `/dev/video0` will be the main "Picture" and `/dev/video1` will be the "in-Picture" camera.
* As root: `modprobe v4l2loopback exclusive_caps=1`
* Verify `/dev/video2` exists and is readable by you.
* Kill whatever application you will be using with this setup (probably your browser).
* As you:
 
      ffmpeg \
        -f v4l2 -c:v mjpeg -fflags nobuffer -fflags flush_packets -video_size 320x240 -i /dev/video1 \
        -f v4l2 -c:v mjpeg -fflags nobuffer -fflags flush_packets -video_size 1920x1080 -i /dev/video0 \
        -filter_complex \
          "nullsrc=size=1920x1080 [bg];
           [0:v] setpts=PTS-STARTPTS [pip];
           [1:v] setpts=PTS-STARTPTS [main];
           [bg][main] overlay [ovly];
           [ovly][pip] overlay" \
        -c:v rawvideo -pix_fmt yuyv422  -f v4l2 /dev/video2

* Restart the browser and go to whatever videoconferencing site you are using. Select the dummy camera from the camera selection settings.
* Profit!