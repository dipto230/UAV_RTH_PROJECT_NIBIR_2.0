#include <iostream>
#include <windows.h>
#include <string>

HANDLE serial;

void initSerial()
{
    serial = CreateFile(
        "COM7",                 // Arduino port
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

void sendData(std::string data)
{
    DWORD bytes;

    WriteFile(serial, data.c_str(), data.size(), &bytes, NULL);

    // important: force send to Arduino
    FlushFileBuffers(serial);
}

int main()
{

    initSerial();

    Sleep(2000);   // Arduino reset wait

    float x = 100;
    float y = 100;
    float voltage = 16.8;
    float temperature = 30;

    while(true)
    {

        std::string data =
            std::to_string(x) + "," +
            std::to_string(y) + "," +
            std::to_string(voltage) + "," +
            std::to_string(temperature) + "\n";

        sendData(data);

        std::cout << "Sent: " << data;

        x += 1;
        y += 1;

        voltage -= 0.1;
        temperature += 0.2;

        Sleep(1000);
    }

}