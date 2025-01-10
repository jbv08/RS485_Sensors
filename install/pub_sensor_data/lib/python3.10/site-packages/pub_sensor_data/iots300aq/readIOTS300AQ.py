#!/usr/bin/env python3
import time
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class readAQ:
    def run (slaveID):
        #pymodbus_apply_logging_config("DEBUG")
        #print ("Open")
            client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)
            client.connect()

            try:
                #print ("Connection Established")
                PMcollect =client.read_holding_registers(address= 0x0000, count= 0x0002 , slave = slaveID)
                #oldPM10_collect =client.read_holding_registers(address= 0x0001, count= 0x0001 , slave = slaveID)
                #print ("Old PM2.5 Value =", PMcollect.registers[0])
                #print ("Old PM10 Value =", PMcollect.registers[1])
        
                PM2_5 = PMcollect.registers[0]
                PM10 = PMcollect.registers[1]
                client.close()
                return (PM2_5,PM10)

            except Exception as e:
                print ("failed to connect IOTS300AQ",e)
                client.close()
                #time.sleep(0.5)
                return(0,0)
    run(1)