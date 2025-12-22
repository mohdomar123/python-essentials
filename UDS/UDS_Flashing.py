import time
import logging
from typing import Optional, List, Dict, Tuple
from abc import abstractmethod, ABC
from enum import Enum
from dataclasses import dataclass

""" Configuring Logging"""

logging.basicConfig(level=logging.INFO, format='%(asctime)-%(name)s-%(levelname)s-%(message)s')

"""Output will be something lis this : 2025-12-20 14:47:32,123 - root - INFO - User logged in successfully"""

logger = logging.getLogger(__name__)


class UDSService(Enum):
    """UDS Service Identifiers"""

    DIAGNOSTIC_SESSION_CONTROL = 0x10
    ECU_RESET = 0x11
    READ_DATA_BY_IDENTIFIER = 0x22
    SECURITY_ACCESS = 0x27
    ROUTINE_CONTROL = 0x31
    REQUEST_DOWNLOAD = 0x34
    TRANSFER_DATA = 0x36
    REQUEST_TRANSFER_EXIT = 0x37

    """ The items in UDSService class are Enum members, not regular class variables. 
    While they appear syntactically similar, they have distinct behavior and scope characteristics
    These are special singleton instances of the UDSService class """


class DiagnosticSession(Enum):
    """Diagnostic Session Types"""
    DEFAULT = 0x01
    PROGRAMMING = 0x02
    EXTENDED = 0x03


class NegativeResponseCode(Enum):
    """Common UDS Negative Response Codes"""

    GENERAL_REJECT = 0x10
    SERVICE_NOT_SUPPORTED = 0x11
    SUB_FUNCTION_NOT_SUPPORTED = 0x12
    INCORRECT_MESSAGE_LENGTH = 0x13
    CONDITIONS_NOT_CORRECT = 0x22
    REQUEST_OUT_OF_RANGE = 0x31
    SECURITY_ACCESS_DENIED = 0x33
    INVALID_KEY = 0x35
    EXCEEDED_NUMBER_OF_ATTEMPTS = 0x36
    REQUIRED_TIME_DELAY_NOT_EXPIRED = 0x37


@dataclass
class SecurityAccessConfig:
    """Security Access Configuration"""
    level: int = 0x01
    max_attempts: int = 4
    lockout_time: int = 10000  # milliseconds
    retry_delay: int = 500  # milliseconds
    """ An object might be created as  sec_cfg = SecurityAccessConfig(level=0x11, max_attempts=5) """


@dataclass
class FlashConfig:
    """Flash Programming Configuration"""
    memory_address: int
    memory_size: int
    block_sequence_counter: int = 1
    max_block_length: int = 0xFF
    checksum_routine_id: int = 0xFF00

    """memory_address: int
    Start address in ECU memory where the firmware will be programmed.

    memory_size: int
    Total size of the region to be programmed.

    block_sequence_counter: int = 1
    Initial value for the block counter used with TransferData (0x36).

    max_block_length: int = 0xFF
    Maximum payload size per transfer block (here 255 bytes).

    checksum_routine_id: int = 0xFF00
    Routine ID for the checksum / integrity verification via RoutineControl (0x31)."""


class UDSException(Exception):
    """Base exception for UDS operations"""
    pass


class SecurityAccessException(UDSException):
    """Exception for Security Access Failures
    Inherits from UDSException (not directly from Exception),
    creating a hierarchy. This represents failures specifically during seed-key authentication (0x27 service)."""
    pass


class TransferFailureException(UDSException):
    """Exception for data transfer failure
    Also inherits from UDSException, handling errors during firmware download (0x34, 0x36, 0x37 services"""
    pass


""" Exception (Built-in Python class)
     └── UDSException (Your custom base)
         ├── SecurityAccessException (Specific: 0x27 failures)
         └── TransferException (Specific: 0x34/0x36/0x37 failures) """
