# 💡 Teachable Machine + IoT
A fun Machine Learning practice I did during my IoT class.
This is a webpage that uses [Teachable Machine] (https://teachablemachine.withgoogle.com/train) by Google to classify webcam images and send ON/OFF commands to an ESP32 over HTTP.
## How It Works
- Upon starting the camera, a Teachable Machine model (2 classes: ON, OFF) is loaded from the provided URL (you will train the model before via the link above to get the model link)
- The webcam is captured with TensorFlow.js and the images are sent to the model
- When the model detects ON/OFF and the detection remains stable, a request is sent to the ESP32 (http://<ESP32-IP>:<PORT>/led?state=on| http://<ESP32-IP>:<PORT>/led?state=off)
- The ESP32 toggles its GPIO LED
  
