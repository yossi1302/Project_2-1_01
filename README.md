# Project_2-1_01

This project involves the creation of a program which uses eye tracking to create a parallax effect on the user's screen, making it seem as though they are looking through a window.  For this, we used the Python language as well as these following libraries:

- OpenCV for webcam capture
- Mediapipe for the face landmark model
- Panda3D for rendering the 3D scene
- Flet for the GUI

## Running the demo

1. Create a virtual environment for Python: `python -m venv <path to venv>`
2. Activate the virtual environment
3. Install the required libraries: `pip install -r requirements.txt`
4. Run the demo from the project folder: `python demo.py`

Choose Paris or New York on the home page. The city view follows your eye position and shows the live tracking metrics. Use **Menu** to return to city selection, and **Quit** on the home page to close the app. The metrics panel includes a button explaining each measurement.

The Eiffel Tower model needs `panda3d-gltf`, which is included in `requirements.txt`. If you already have a virtual environment, reinstall the requirements before running the merged app. The optional Statue of Liberty model is not included; New York still loads without it.

## Main components

The program is made up of a number of interconnected components:

- The eye tracker
- The renderer
- Projection math functions
- The GUI

## Data flow

The inputs to the program are the webcam steam from OpenCV and the face landmark model. These both are fed into Mediapipe to generate a list of landmarks, which contain many features, including the iris center points which we are especially interested in.

From these points we pick out the two iris points. We can use these to estimate the direction the user is looking towards. The distance between the eyes can be used to calculate the distance from the webcam, since the eyes appear closer together as the user leans away.

This eye position is used in the off-axis projection calculations. This projection is appropriate for approximating the way the image would change if the user did actually look through a window. The calculations are then used to configure the Panda3D camera and Lens objects, which are used in the renderer.

The Panda3D scene is prepared with a tree of objects we prepared in advance. This will act as the scene on the other side of the metaphorical window. This is combined with the off-axis projection to create frames rendered into an off-screen pixel buffer.

We use an off-screen buffer since we are using a Flet GUI instead of a native Panda3D window. The Flet GUI uses a RawImage component which we can provide with a numpy array containing the pixel data. Every time a frame is rendered, which happens on a timer about 60 times per second, the image data from the frame is pushed to this Flet component.

The webcam source is also sampled regularly and pushed to its own Flet RawImage component. A live eye-tracking panel sits beside the camera preview.

## Eye-tracking metrics

The panel refreshes five times per second and uses the last five seconds of completed tracking calls:

- **Tracking FPS:** completed calls per second, including calls where no eyes were detected. This is measured throughput, not the inverse of tracker latency or the renderer's FPS.
- **Detection rate:** the percentage of processed frames with a valid eye pair and position estimate. The panel also shows detected and processed frame counts.
- **Median and P95 latency:** time spent inside `Tracker.find`, including colour conversion and MediaPipe inference. Camera capture, waiting for a worker thread, rendering, and GUI updates are excluded. P95 is the linearly interpolated 95th percentile of all calls in the window, including missed detections.
- **Last detected:** time since the last valid position. Current position and eye separation disappear when a detection fails, the camera reports an error, or no tracking result has arrived for a second. The scene keeps its last known viewpoint.
- **Estimated position:** horizontal offset, vertical offset, and distance from the screen in centimetres, plus eye separation in pixels. These estimates use the existing assumed eye spacing and focal length; they are not measurements of tracking accuracy.

Before five seconds have elapsed, FPS uses the elapsed session time. Empty windows show a dash for detection and latency, rather than a misleading zero. Camera failures have a separate status and are not added as fake detector calls. The panel reports tracker failures in the app, with details in the terminal.

The calculations live in `metrics.py`. The metrics and their help dialog remain available in both city scenes.

## Future plans

For the future, we plan to improve the existing components and add some more features which would allow greater control and introspection into the program. We would also like to improve the default scene and provide other options for the illusion that is used.

## Credits

- Eiffel Tower model (Paris): [Free3D](https://free3d.com/fr/3d-model/tour-eiffel-237685.html), free licence.
- Gondola model (Venice): [1DesignTool 3D library](https://1designtool.com/3d/models/canal-city-gondola), free licence.
- Statue of Liberty (New York): [Innerscene] (https://www.innerscene.com/tools/library/3d-parts/statue-of-liberty-on-its-pedestal-c8a7318f), free licence.

