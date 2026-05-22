import os 
import time 
import json 
import asyncio 
import requests 
import re
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        #FastAPI 
import uvicorn
from typing import Union 
from fastapi import FastAPI,File,UploadFile,Request,Form
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates 
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
import serial  #Import serial control 
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
app = FastAPI()

store_sensory = {} #Store the current sensory data processing 
@app.get("/get_totalsense") 
async def get_totalsense():
        return store_sensory #Getting the total sensory data store
@app.post("/sensory_message") #Getting the sensory message 
async def Sensorydataprocessing(request: Request):
         sense_message = await request.json() #Geting the message of sensor list JSON 
         for cs in list(sense_message):  #Getting the list of the key and value of sensory store inside the dictionary 
            store_sensory[cs] = sense_message[cs] #Getting the sensory store data 
         print(store_sensory)                            
         return store_sensory #Getting the feedback sensor sensory store 

#Read and write post requests to get the data of the sensor also control serial communication device 
@app.post("/motor_neuron")  
async def Joint_motion_control(request: Request):
          motion_message = await request.json()
          print("Motor neuron control",motion_message) #Getting the motion message control 
          #Function to control the motion system 
          


if __name__ =="__main__":

         uvicorn.run("robotic_back_bone_system:app",host="0.0.0.0",port= 8095) 
             
                                       


