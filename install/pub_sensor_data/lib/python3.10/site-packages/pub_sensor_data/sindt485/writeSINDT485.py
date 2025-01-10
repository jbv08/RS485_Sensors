#!/usr/bin/env python3
# For writing the modbus address on to the accelerometer but not working at the moment. Use the software provided by the manufacturerr for changing address
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class writeSindt485:
    def run (nSlaveID,cSlaveID):
        pymodbus_apply_logging_config("DEBUG")

        print ("Open")
        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)

        client.connect()

        if client.connect():
            print ("Connection Established")
            #readSlave = client.read_holding_registers(address=0x0320, count= 0x0001, slave=cSlaveID)
            writeSlave = client.write_register(address=0x001A,value=nSlaveID,slave=cSlaveID)
            client.close()
        else:
            print ("failed to connect")
