#!/usr/bin/env python3
import time
import asyncio
import logging
from pymodbus import ModbusException
import pub_sensor_data.nextpm.readNextPMFn as readNextPMFn
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)

class readNextPM:
    def run (slaveID):
        #pymodbus_apply_logging_config("DEBUG")
        #print ("Open")

        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB1',stopbits= 1, parity= 'E', baudrate= 9600, bytesize= 8)
        client.connect()
        try:
            #print ("Connection Established")   
            C_1_0_L_collect =client.read_holding_registers(address= 0x0033, count= 0x0004 , slave = slaveID)
            C_2_5_L_collect =client.read_holding_registers(address= 0x0039, count= 0x0004 , slave = slaveID)
            C_10_0_L_collect=client.read_holding_registers(address= 0x0045, count= 0x0004 , slave = slaveID)
            C_1_0_L = readNextPMFn.combined_hex(C_1_0_L_collect.registers[0],C_1_0_L_collect.registers[1])
            C_2_5_L = readNextPMFn.combined_hex(C_2_5_L_collect.registers[0],C_2_5_L_collect.registers[1])
            C_10_0_L =readNextPMFn.combined_hex(C_10_0_L_collect.registers[0],C_10_0_L_collect.registers[1])
            print ("Concentration per litre for 1µm for 10s average =", C_1_0_L)
            #print ("Concentration per litre for 2.5µm for 10s average =", C_2_5_L)
            #print ("Concentration per litre for 10µm for 10s average =", C_10_0_L)
            #C_L = [C_1_0_L,C_2_5_L,C_10_0_L]
            client.close()
            return(C_1_0_L,C_2_5_L,C_10_0_L)
                
        except Exception as e:
            print ("failed to connect NEXTPM",e )
            client.close()
            #time.sleep(0.5)
            return (0,0,0)
    run(8)


