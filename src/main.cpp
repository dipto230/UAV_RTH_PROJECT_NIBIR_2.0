#include <iostream>
#include <windows.h>
#include <string>

HANDLE serial;

// Serial Port Initialize
void initSerial()
{
    serial = CreateFile(
        "COM7",                 // Arduino COM Port
        GENERIC_WRITE,
        0,
        NULL,
        OPEN_EXISTING,
        FILE_ATTRIBUTE_NORMAL,
        NULL
    );

    if(serial == INVALID_HANDLE_VALUE)
    {
        std::cout << "Serial Port Error\n";
        exit(1);
    }

    std::cout << "Serial Connected\n";

    DCB dcbSerialParams = {0};
    dcbSerialParams.DCBlength = sizeof(dcbSerialParams);

    GetCommState(serial, &dcbSerialParams);

    dcbSerialParams.BaudRate = CBR_9600;
    dcbSerialParams.ByteSize = 8;
    dcbSerialParams.StopBits = ONESTOPBIT;
    dcbSerialParams.Parity   = NOPARITY;

    SetCommState(serial, &dcbSerialParams);
}

// Send Data to Arduino
void sendData(std::string data)
{
    DWORD bytes;

    WriteFile(serial, data.c_str(), data.size(), &bytes, NULL);

    FlushFileBuffers(serial);
}

int main()
{

    initSerial();

    Sleep(2000); // Arduino Reset Wait

    float x = 100;
    float y = 100;
    float voltage = 16.8;

    while(true)
    {

        std::string data =
            std::to_string(x) + "," +
            std::to_string(y) + "," +
            std::to_string(voltage) + "\n";

        sendData(data);

        std::cout << "Sent: " << data;

        // Drone movement simulation
        x += 1;
        y += 1;

        // Battery drain simulation
        voltage -= 0.05;

        if(voltage < 12.0)
            voltage = 16.8; // reset battery

        Sleep(1000);
    }

}