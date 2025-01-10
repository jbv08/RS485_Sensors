#!/usr/bin/env python3
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class writeNextPM:
    def write_slaveID (c_slaveID,n_slaveID):
        pymodbus_apply_logging_config("DEBUG")

        print ("Open")
        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'E', baudrate= 115200, bytesize= 8)

        client.connect()

        if client.connect():
            print ("Connection Established")
            
            #new_SlaveID = client.write_registers(address=0x58,values=n_slaveID,slave=c_slaveID)
            baudrate = client.write_registers (address= 0x70,values= n_slaveID,slave= c_slaveID)
            #print (new_SlaveID.registers[0])
            client.close()
        else:
            print ("failed to connect")