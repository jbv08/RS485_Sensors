#!/usr/bin/env python3
import json
import rclpy
from pub_sensor_data.nos import run as NOS
from rclpy.node import Node
from std_msgs.msg import String
import time
from datetime import datetime
class SensorNode(Node):

    def __init__(self):
       super().__init__("pub_sensor_data")
       self.publisher_ = self.create_publisher(String,'sensor_topic', 10)
       timer_period = 0.5
       self.timer = self.create_timer(timer_period, self.timer_callback)
       #self.get_logger().info('Publisher Node has been started')
       self.count = 0

    def timer_callback(self):
        timestamp = datetime.now().isoformat()  # ISO format timestamp: 'YYYY-MM-DDTHH:MM:SS.mmmmmm'
        time = self.get_clock().now().to_msg().sec
        [Aq1,Aq2,Aq3,Noise1,Voc1,Voc2,Gyro1,Gyro2]= NOS()
        data = {
            "Air Quality Sensor 1" : {
            "Sensor name": "IOTS300AQ",
            "Sensor type": "Air Quality Sensor", 
            "timestamp" : timestamp,
            "Air Quality Sensor Values": {
            "Mass concentration in μg / m3 of particles size < 2.5 μm": Aq1[0],
            "Mass concentration in μg / m3 of particles size < 10 μm": Aq1[1]
            }
            },
            "Air Quality Sensor 2" : {
            "Sensor name": "NextPM",
            "Sensor type": "Air Quality Sensor", 
            "timestamp" : timestamp,
            "time" : time,
            "Air Quality Sensor Values": {
            "Mass concentration in μg / m3 of particles size < 1 μm": Aq2[0],
            "Mass concentration in μg / m3 of particles size < 2.5 μm": Aq2[1],
            "Mass concentration in μg / m3 of particles size < 10 μm" :Aq2[2]
            }
            },
            "Air Quality Sensor 3" : {
            "Sensor name": "NextPM",
            "Sensor type": "Air Quality Sensor", 
            "timestamp" : timestamp,
            "Air Quality Sensor Values": {
            "Mass concentration in μg / m3 of particles size < 1 μm": Aq3[0],
            "Mass concentration in μg / m3 of particles size < 2.5 μm": Aq3[1],
            "Mass concentration in μg / m3 of particles size < 10 μm" :Aq3[2]
            }
            },
            "Noise Sensor 1" : {
            "Sensor name": "IOTS300NOIS",
            "Sensor type": "Noise Sensor", 
            "timestamp" : timestamp,
            "Noise Sensor Values": {
            "Noise measurement value in dB": Noise1[0]
            }
            },
            "Vibration Sensor 1" : {
            "Sensor name": "SINDT485",
            "Sensor type": "Inclinometer, Accelerometer+Gyroscope+Tilt Angle Sensor", 
            "timestamp" : timestamp,
            "Vibration Sensor Values": {
            "Acceleration X in m/sec2 " : Gyro1[0],
            "Acceleration Y in m/sec2 " : Gyro1[1],
            "Acceleration Z in m/sec2 " : Gyro1[2],
            "Angular Velocity X in deg/sec " : Gyro1[3],
            "Angular Velocity Y in deg/sec " : Gyro1[4],
            "Angular Velocity Z in deg/sec " : Gyro1[5],
            "Roll Angle X in deg " : Gyro1[6],
            "Pitch Angle Y in deg" : Gyro1[7],
            "Yaw Angle Z in deg " : Gyro1[8],
            }
            },
            "Vibration Sensor 2" : {
            "Sensor name": "SINDT485",
            "Sensor type": " Inclinometer+Accelerometer+Gyroscope+Tilt Angle Sensor", 
            "timestamp" : timestamp,
            "Vibration Sensor Values": {
            "Acceleration X in m/sec2 " : Gyro2[0],
            "Acceleration Y in m/sec2 " : Gyro2[1],
            "Acceleration Z in m/sec2 " : Gyro2[2],
            "Angular Velocity X in deg/sec " : Gyro2[3],
            "Angular Velocity Y in deg/sec " : Gyro2[4],
            "Angular Velocity Z in deg/sec " : Gyro2[5],
            "Roll Angle X in deg " : Gyro2[6],
            "Pitch Angle Y in deg" : Gyro2[7],
            "Yaw Angle Z in deg " : Gyro2[8],

            }
            },
            "VOC Sensor 1" : {
            "Sensor name": "SINDT485",
            "Sensor type": "Volatile organic compounds Sensor", 
            "timestamp" : timestamp,
            "VOC Sensor Values": {
            "Temperature Value in °C " : Voc1[0],
            "Humidity Value in rH" : Voc1[1],
            "VOC Value in Air Quality Index " : Voc1[2],
            }
            },
            "VOC Sensor 1" : {
            "Sensor name": "SINDT485",
            "Sensor type": "Volatile organic compounds Sensor", 
            "timestamp" : timestamp,
            "VOC Sensor Values": {
            "Temperature Value in °C " : Voc2[0],
            "Humidity Value in rH" : Voc2[1],
            "VOC Value in Air Quality Index " : Voc2[2],
            }
            },
            "Weighing Scale 1" : {
            "Sensor name": "Adam CPW",
            "Sensor type": "Weighing Scale", 
            "timestamp" : timestamp,
            "Weighing Scale Values": {
            "Weight in kg": 0
            }
            }
            
        }
        sensor_json_data = json.dumps(data)
        msg = String()
        msg.data = sensor_json_data
        self.count += 1
        self.get_logger().info(f"Publishing {msg.data}")



def main(args=None):
    rclpy.init(args=args)


    #create node
    Sensor = SensorNode()
    #use node
    rclpy.spin(Sensor)
    #destroy nodes
    rclpy.shutdown()

if __name__ == "__main__":
    main()