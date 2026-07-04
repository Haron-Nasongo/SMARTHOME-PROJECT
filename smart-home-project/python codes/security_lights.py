from datetime import datetime
import random
import time


class SecurityLights:

    def __init__(self):
        self.status = "OFF"
        self.mode = "DAY MODE"
        self.brightness = 0
        self.motion_detected = False
        self.rain_detected = False


    def rain_sensor(self):
        
        self.rain_detected = random.choice([True, False])

    
    def update_lights(self):

        self.rain_sensor()

        current_hour = datetime.now().hour

        
        if current_hour >= 18 or current_hour < 6:

            self.status = "ON"
            self.mode = "NIGHT MODE"

            
            self.motion_detected = random.choice([True, False])

            if self.motion_detected:
                self.brightness = 100

            elif self.rain_detected:
                
                self.brightness = 80

            else:
                
                self.brightness = 40

        else:

            self.status = "OFF"
            self.mode = "DAY MODE"
            self.motion_detected = False
            self.brightness = 0

    
    def security_alert(self):

        if self.motion_detected:
            print("🚨 SECURITY ALERT")
            print("Motion Detected!")
            print("📷 CCTV Recording Started")
            print("📱 Homeowner Notified")

        elif self.rain_detected and self.status == "ON":
            print("🌧 Rain Detected")
            print("💡 Outdoor lights increased to 80% brightness.")
            print("🚶 Walkways are now better illuminated.")

        else:
            print("✅ All systems normal.")

    
    def display_status(self):

        self.update_lights()

        print("\n==========================================")
        print(" SMART HOME SECURITY LIGHTING SYSTEM")
        print("==========================================")
        print("Time              :", datetime.now().strftime("%I:%M:%S %p"))
        print("Mode              :", self.mode)
        print("Security Lights   :", self.status)
        print("Brightness        :", str(self.brightness) + "%")
        print("Motion Detected   :", self.motion_detected)
        print("Rain Detected     :", self.rain_detected)

        self.security_alert()

        print("==========================================\n")


def main():

    security = SecurityLights()

    while True:

        security.display_status()

        time.sleep(30)


if __name__ == "__main__":
    main()