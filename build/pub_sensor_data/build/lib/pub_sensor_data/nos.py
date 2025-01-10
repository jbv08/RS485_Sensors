#!/usr/bin/env python3

import time
#from pub_sensor_data.nextpm.readNextPM import readNextPM
import pub_sensor_data.adamcpw.adamcpw as adamcpw
import pub_sensor_data.iots300nois.readIOTS300NOIS as readIOTS300NOIS
import pub_sensor_data.iots300aq.readIOTS300AQ as readIOTS300AQ
import pub_sensor_data.nextpm.readNextPM as readNextPM
import pub_sensor_data.sindt485.readSINDT485 as readSINDT485
import pub_sensor_data.ver10modb.readVER10MODB as readVER10MODB

def run():

    weight1 = adamcpw.readWeight.run()
    Aq1 = readIOTS300AQ.readAQ.run(1)
    Noise1 = readIOTS300NOIS.readNois.run(2)
    Voc1 = readVER10MODB.readVER10.run(3)
    Voc2 = readVER10MODB.readVER10.run(4)
    Gyro1 = readSINDT485.readSindt485.run(5)
    Gyro2 = readSINDT485.readSindt485.run(6)

    time.sleep(0.04)
    Aq2 = readNextPM.readNextPM.run(7)

    time.sleep(0.04)
    Aq3 = readNextPM.readNextPM.run(8)

    WEIGHT = (weight1,)
    AQ = Aq1 + Aq2 + Aq3
    GYRO = Gyro1 + Gyro2
    NOISE = (Noise1,)
    VOC = Voc1 + Voc2

    sensValue = AQ+NOISE+GYRO+VOC+WEIGHT
    return [Aq1,Aq2,Aq3,NOISE,Voc1,Voc2,Gyro1,Gyro2]
#run()