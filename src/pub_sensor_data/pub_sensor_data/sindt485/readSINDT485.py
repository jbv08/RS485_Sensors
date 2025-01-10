#!/usr/bin/env python3
import time
import  pub_sensor_data.sindt485.readSINDT485Fn as function
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)

class readSindt485:

    #open ports
    def run (slaveID):

        #pymodbus_apply_logging_config("DEBUG")
        #print ("Open")
        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)
        client.connect()

        try:
            #print ("Connection Established")
            #send unlock command

            unlock = client.write_register (address=0x0069,value= 0xB588,slave=slaveID)
            #read acceleration
            acceleration = client.read_holding_registers(address=0x0034, count = 0x0003, slave= slaveID)
            angular_vel = client.read_holding_registers(address= 0x0037, count= 0x0003 , slave = slaveID)
            magnetic_field = client.read_holding_registers (address=0x003A, count = 0x0003, slave= slaveID)
            roll_pitch_yaw = client.read_holding_registers (address= 0x003D, count= 0x0003, slave=slaveID)


            acc_x,acc_y,acc_z= function.ang_vel.acc(acceleration)
            av_x,av_y,av_z= function.ang_vel.ang(angular_vel)
            h_x,h_y,h_z = function.ang_vel.mag(magnetic_field)
            ang_r,ang_p,ang_y = function.ang_vel.rpy(roll_pitch_yaw)
            Acc = (acc_x,acc_y,acc_z)
            Ang = (av_x,av_y,av_z)
            Mag = (h_x,h_y,h_z)
            Rpy = (ang_r,ang_p,ang_y)
            client.close()
            return(acc_x,acc_y,acc_z,av_x,av_y,av_z,ang_r,ang_p,ang_y)
            #return (Acc,Ang,Mag,Rpy)

            
        except Exception as e:
            print ("failed to connect SINDT485",slaveID,e)
            client.close()
            #time.sleep(0.5)
            return (0,0,0,0,0,0,0,0,0)
    run(5)