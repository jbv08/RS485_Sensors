import time
import pymodbus.client as ModbusClient
from pymodbus import (
    ExceptionResponse,
    FramerType,
    ModbusException,
    pymodbus_apply_logging_config,
)
class readVER10:
    def run (slaveID):
        #pymodbus_apply_logging_config("DEBUG")
        #print ("Open")

        client = ModbusClient.ModbusSerialClient('/dev/ttyUSB0',stopbits= 1, parity= 'N', baudrate= 9600, bytesize= 8)
        client.connect()

        try:
            #print ("Connection Established")
                    
            Temperature_collect =client.read_input_registers(address= 0x0190, count= 0x0001 , slave = slaveID)
            Humidity_collect =client.read_input_registers(address= 0x0191, count= 0x0001 , slave = slaveID)
            CO2_collect=client.read_input_registers(address= 0x0192, count= 0x0001 , slave = slaveID)
            VOC_Collect = client.read_input_registers(address= 0x0193, count= 0x0001 , slave = slaveID)

            temp = Temperature_collect.registers[0]/10
            hum = Humidity_collect.registers[0]/10
            voc = VOC_Collect.registers[0]
            #print ("Temperature Value =", Temperature_collect.registers[0]/10)
            #print ("Humidity Value =", Humidity_collect.registers[0]/10)
            #print ("CO2 Value =", CO2_collect.registers[0])
            #print ("VOC Value =", VOC_Collect.registers[0])    
            client.close()
            return (temp,hum,voc)
        
        except Exception as e:
            print ("failed to connect VER10MODB",e)
            client.close()
            #time.sleep(0.5)
            return(0,0,0)