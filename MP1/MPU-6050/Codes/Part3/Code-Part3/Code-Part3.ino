/* MPU-6050 as a Game Controller
* Robotics Course semester spring 2024 - MiniProject #1
*/ 

#include "I2Cdev.h"
#include "MPU6050_6Axis_MotionApps20.h"
#if I2CDEV_IMPLEMENTATION == I2CDEV_ARDUINO_WIRE
    #include "Wire.h"
#endif

// ================================================================
//                          Variables                       
// ================================================================


MPU6050 mpu;

bool dmpReady = false;  
uint8_t devStatus;
uint8_t fifoBuffer[64];

Quaternion q;                 // [w, x, y, z]         quaternion container
VectorFloat gravity;          // [x, y, z]            gravity vector
float ypr[3];                 // [yaw, pitch, roll]   yaw/pitch/roll container and gravity vector



// ================================================================
//                          INITIAL SETUP                       
// ================================================================

void setup() 
{
  #if I2CDEV_IMPLEMENTATION == I2CDEV_ARDUINO_WIRE
    Wire.begin();
    Wire.setClock(400000);
  #elif I2CDEV_IMPLEMENTATION == I2CDEV_BUILTIN_FASTWIRE
    Fastwire::setup(400, true);
  #endif

  Serial.begin(250000);
  while (!Serial);

  // Initializing I2C devices
  mpu.initialize();

  // Initializing DMP
  devStatus = mpu.dmpInitialize();

  mpu.setXGyroOffset(220);
  mpu.setYGyroOffset(76);
  mpu.setZGyroOffset(30); //-85
  mpu.setZAccelOffset(1788); 

  if (devStatus == 0) 
  {
    mpu.CalibrateAccel(6);
    mpu.CalibrateGyro(6);
    mpu.PrintActiveOffsets();

    // Enabling DMP
    mpu.setDMPEnabled(true);
    dmpReady = true;
  } 
}


// ================================================================
//                        MAIN PROGRAM LOOP                       
// ================================================================

void loop() 
{
  if (!dmpReady) return;

  // read a packet from FIFO
  if (mpu.dmpGetCurrentFIFOPacket(fifoBuffer)) 
  { 
    // display Euler angles in degrees
    mpu.dmpGetQuaternion(&q, fifoBuffer);
    mpu.dmpGetGravity(&gravity, &q);
    mpu.dmpGetYawPitchRoll(ypr, &q, &gravity);
    float roll = ypr[2] * 180/M_PI;
    float pitch = ypr[1] * 180/M_PI;
    float yaw = ypr[0] * 180/M_PI;
    
    Serial.print(roll);  // roll
    Serial.print(" ");
    Serial.print(pitch);  // pitch
    Serial.print(" ");
    Serial.println(yaw); // yaw
  }
}
