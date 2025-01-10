#!/usr/bin/env python3
class ang_vel:
    def acc(ACC):
        ACC_DIV = 32768
        ACC_MUL = 16*9.8
        ACC_X = (ACC.registers[0]/ACC_DIV)*ACC_MUL
        ACC_Y = (ACC.registers[1]/ACC_DIV)*ACC_MUL
        ACC_Z = (ACC.registers[1]/ACC_DIV)*ACC_MUL

        #print ("Acceleration X :", ACC_X,"m/sec2")
        #print ("Acceleration Y :", ACC_Y,"m/sec2")
        #print ("Acceleration Z :", ACC_Z,"m/sec2")
        
        return ACC_X,ACC_Y,ACC_Z
    
    def ang(AV):
        ANG_DIV= 32768
        ANG_MUL = 2000
        AV_X = (AV.registers[0]/ANG_DIV)*2000
        AV_Y = (AV.registers[1]/ANG_DIV)*2000
        AV_Z = (AV.registers[1]/ANG_DIV)*2000

        #print ("Angular Velocity X :", AV_X,"deg/sec")
        #print ("Angular Velocity Y :", AV_Y,"deg/sec")
        #print ("Angular Velocity Z :", AV_Z,"deg/sec")

        return AV_X,AV_Y,AV_Z
      
    def mag(H):
        H_X = H.registers[0]
        H_Y = H.registers[1]
        H_Z = H.registers[2]

        #print ("Magnetic Field X :", H_X,"LSB")
        #print ("Magnetic Field Y :", H_Y,"LSB")
        #print ("Magnetic Field Z :", H_Z,"LSB")

        return H_X,H_Y,H_Z
    
    def rpy(RPY):
       RPY_DIV = 32768
       RPY_MUL = 180
       ANG_R = (RPY.registers[0]/RPY_DIV)*180
       ANG_P = (RPY.registers[1]/RPY_DIV)*180
       ANG_Y = (RPY.registers[2]/RPY_DIV)*180

       #print("Roll Angle X : ", ANG_R, "deg")
       #print("Pitch Angle Y : ",ANG_P, "deg")
       #print("Yaw Angle Z : ", ANG_Y,"deg")

       return ANG_R,ANG_P,ANG_Y