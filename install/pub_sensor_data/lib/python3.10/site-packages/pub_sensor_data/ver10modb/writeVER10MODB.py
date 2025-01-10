# For writing the modbus address on to the VOC sensor.
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class writeVER10:
    def run (nSlaveID,cSlaveID):
        pymodbus_apply_logging_config("DEBUG")

        print ("Open")
        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)

        client.connect()

        if client.connect():
            print ("Connection Established")
            #readSlave = client.read_holding_registers(address=0x0320, count= 0x0001, slave=cSlaveID)
            writeSlave = client.write_register(address=0x0320,value=nSlaveID,slave=cSlaveID)
            persist = client.write_register(address= 0x032B, value=1,slave= cSlaveID)
            persist = client.write_register(address= 0x032A, value=1,slave= cSlaveID)
            #print("Slave Address :",readSlave[1])
            client.close()
        else:
            print ("failed to connect")