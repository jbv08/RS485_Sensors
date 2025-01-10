#!/usr/bin/env python3
import serial

class readWeight():
    def run():
        try:
            s = serial.Serial('/dev/ttyUSB2',baudrate=9600)
            data = s.readline()
            try: 
                weight = data.decode('Ascii')
                w = float(weight[7]+weight[8]+weight[9]+weight[10]+weight[11]+ weight[12])
                print(weight[7],weight[8],weight[9],weight[10],weight[11], weight[12])
            except:
                w = 0.0
                print ("Weight Error")
                
            return(w)
        except:
            print ("Weighing Scale Connection Error")
    run()