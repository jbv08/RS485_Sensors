#!/usr/bin/env python3
import time
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class readNois:
    def run (slaveID):
        #pymodbus_apply_logging_config("DEBUG")
        #print ("Open")
        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB1',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)
        client.connect()

        try:
            #print ("Connection Established")
                NoiseCollect =client.read_holding_registers(address= 0x0000, count= 0x0001 , slave = slaveID)
                print ("Noise Value =", NoiseCollect.registers[0])
                nois = NoiseCollect.registers[0]
                client.close()
                return(nois)
        except Exception as e:
            print ("failed to connect IOTS300NOIS",e)
            client.close()
            #time.sleep(0.5)
            return (0)
    run(2)