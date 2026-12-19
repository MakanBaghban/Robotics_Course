/* Angle Filtering with MPU6050
* Robotics Course semester spring 2024 _ MiniProject #1
*/
#include <Kalman.h> 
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

// Create the Kalman instances
Kalman kalmanX; 
Kalman kalmanY;
Kalman kalmanZ;

// Complementary filter constants
#define A1  0.98
#define A2  0.02    // A1 + A2 == 1


float gyroX, gyroY, gyroZ;                 // Calculated gyro using MPU6050
float gyroXrate, gyroYrate, gyroZrate;
float roll, pitch , yaw;                    // Calculated angle without filter
float compAngleX, compAngleY, compAngleZ;  // Calculated angle using a complementary filter
float kalAngleX, kalAngleY, kalAngleZ;     // Calculated angle using a Kalman filter

uint32_t timer;
float dt;          //delta time


// ================================================================
//                          Functions                       
// ================================================================

void calculate_Gyro_Rates()
{
  gyroX = mpu.getRotationX();
  gyroY = mpu.getRotationY();
  gyroZ = mpu.getRotationZ();

  // Convert to deg/s
  gyroXrate = gyroX / 131.0; 
  gyroYrate = gyroY / 131.0; 
  gyroZrate = gyroZ / 131.0; 
}

void Calculate_delta_time()
{
  dt = (float)(micros() - timer) / 1000000; 
  timer = micros();
}

void apply_Complementary_Filter(float accelerometerX , float accelerometerY ,float accelerometerZ)
{
  compAngleX = A1 * (compAngleX + gyroXrate * dt) + A2 * accelerometerX;
  compAngleY = A1 * (compAngleY + gyroYrate * dt) + A2 * accelerometerY;
  compAngleZ = A1 * (compAngleZ + gyroZrate * dt) + A2 * accelerometerZ;  
}

void apply_Kalman_Filter(float AngleX , float  AngleY ,float  AngleZ)
{
  kalAngleX = kalmanX.getAngle(AngleX, gyroXrate, dt);
  kalAngleY = kalmanY.getAngle(AngleY, gyroYrate, dt);
  kalAngleZ = kalmanZ.getAngle(AngleZ, gyroZrate, dt);
}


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

  //------------Angles Initialization------------//

  if (mpu.dmpGetCurrentFIFOPacket(fifoBuffer)) 
  {
    // display Euler angles in degrees
    mpu.dmpGetQuaternion(&q, fifoBuffer);
    mpu.dmpGetGravity(&gravity, &q);
    mpu.dmpGetYawPitchRoll(ypr, &q, &gravity);
    float roll = ypr[2] * 180/M_PI;
    float pitch = ypr[1] * 180/M_PI;
    float yaw = ypr[0] * 180/M_PI;


    // Set starting angles using a complementary filter
    compAngleX = roll;
    compAngleY = pitch;
    compAngleZ = yaw;

    // Set starting angles using a Kalman filter
    kalmanX.setAngle(roll); 
    kalmanY.setAngle(pitch);
    kalmanZ.setAngle(yaw);

    timer = micros();    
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

    roll = ypr[2] * 180/M_PI;     //Calculated by accelerometer
    pitch = ypr[1] * 180/M_PI;    //Calculated by accelerometer
    yaw = ypr[0] * 180/M_PI;      //Calculated by accelerometer

    calculate_Gyro_Rates();

    Calculate_delta_time();

    apply_Complementary_Filter(roll , pitch , yaw);

    apply_Kalman_Filter(roll , pitch , yaw);

    //------------No Filter------------//

    Serial.print(roll);     // roll
    Serial.print(" ");
    Serial.print(pitch);    // pitch
    Serial.print(" ");
    Serial.print(yaw);      // yaw

    //------------Complementary Filter------------//

    Serial.print(" ");
    Serial.print(compAngleX);   // CompX
    Serial.print(" ");
    Serial.print(compAngleY);   // CompY
    Serial.print(" ");
    Serial.print(compAngleZ);   // CompZ


    //------------Kalman Filter------------//

    Serial.print(" ");
    Serial.print(kalAngleX);    // KalmanX
    Serial.print(" ");
    Serial.print(kalAngleY);    // KalmanY
    Serial.print(" ");
    Serial.println(kalAngleZ);  // KalmanZ
  }

}
