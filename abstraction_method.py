from abc import ABC, abstractmethod


class DiagnosticsProtocol(ABC):
    """Abstract base class for automotive diagnostics protocols"""

    def __init__(self,ecu,platform):
            self.ecu = ecu
            self.platform = platform

    @abstractmethod
    def connect(self, ecu_id):
        '''Establish ECU Connection'''
        pass

    @abstractmethod
    def read_dtc(self):
        """Read Diagnostic Trouble Codes"""
        pass

    @abstractmethod
    def clear_dtc(self):
        """Clear Stored DTCs"""
        pass

class CANProtocol(DiagnosticsProtocol):

    def __init__(self, baudrate = 50000):
        self.baudrate = baudrate
        self.connected = False

    def connect(self,ecu_id):
        print(f"Connecting to ECU {ecu_id} via CAN at {self.baudrate} baud")
        return self.connected

    def read_dtc(self):
        if not self.connected:
            return "Connect First"

        return "[P0300,P0400]"

    def clear_dtc(self):
        if not self.connected:
            return False
        print("DTCs cleared")

if __name__ == '__main__':
    can=CANProtocol()
    can.connect('111')











