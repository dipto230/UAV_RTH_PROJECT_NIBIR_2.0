#include <iostream>
#include <fstream>
#include <windows.h>

#include "Battery.h"
#include "EnergyModel.h"
#include "UAV.h"
#include "RTHDecision.h"

HANDLE serial;

void initSerial()
{
    serial = CreateFile(
        "COM3",
        GENERIC_WRITE,
        0,
        0,
        OPEN_EXISTING,
        FILE_ATTRIBUTE_NORMAL,
        0
    );

    if(serial == INVALID_HANDLE_VALUE)
    {
        std::cout << "Serial Port Error\n";
    }
    else
    {
        std::cout << "Serial Connected\n";
    }
}

void sendData(std::string data)
{
    DWORD bytes;
    WriteFile(serial, data.c_str(), data.size(), &bytes, NULL);
}

int main()
{

    initSerial();

    Sleep(2000);

    Battery battery;
    UAV drone;

    while(true)
    {

        double energy = battery.getEnergyAvailable();

        double usableEnergy =
            EnergyModel::temperatureCorrection(energy,battery.temperature);

        double distance = drone.distanceToHome();

        double energyNeeded = distance * 0.5;

        std::cout << "UAV Position: "
                  << drone.current.x << ","
                  << drone.current.y << std::endl;

        std::cout << "Voltage: "
                  << battery.voltage << std::endl;

        std::ofstream file("uav_data.txt");

        file << drone.current.x << " "
             << drone.current.y << " "
             << battery.voltage << " "
             << battery.temperature << std::endl;

        file.close();

        std::string data =
            std::to_string(drone.current.x) + "," +
            std::to_string(drone.current.y) + "," +
            std::to_string(battery.voltage) + "," +
            std::to_string(battery.temperature) + "\n";

        sendData(data);

        if(RTHDecision::emergencyLanding(battery))
        {

            std::cout << "EMERGENCY LANDING\n";
            break;

        }

        else if(RTHDecision::shouldReturnHome(battery))
        {

            std::cout << "RETURN TO HOME\n";

            if(RTHDecision::energyFeasible(usableEnergy,energyNeeded))
            {

                drone.moveTowardsHome(2);

            }
            else
            {

                std::cout << "NOT ENOUGH ENERGY\n";
                break;

            }

        }

        else
        {

            std::cout << "NORMAL FLIGHT\n";

            drone.current.x += 1;
            drone.current.y += 1;

        }

        battery.voltage -= 0.1;
        battery.temperature += 0.2;

        Sleep(1000);
    }

}