*** Settings ***

Library          navigation_system.py
Test Setup       Setup Navigation System
Test Teardown    Teardown Navigation System
Resource          Resources/Amazon.robot
Resource          Resources/Common.robot

*** Variables ***

${START_LOCATION}             Home
${DESTINATION_1}              Office
${DESTINATION_2}              Store

*** Keywords ***


Setup Navigation System
    ${nav}=   Evaluate   navigation_system.NavigationSystem("${START_LOCATION}")  modules= navigation_system
    Set Suite Variable     ${nav}

Teardown Navigation System
    No Operation

Navigate To
    [Arguments]    ${destination}
    ${result}=  Call Method   ${nav}   navigate_to   ${destination}
    RETURN    ${result}

Recalculate route
    [Arguments]    ${new_destination}
    ${result}=  Call Method   ${nav}   recalculate_route     ${new_destination}
    RETURN    ${result}
    
Location Should Be
    [Arguments]    ${expected_location}
    Should Be Equal    ${nav.current_location}    ${expected_location}

*** Test Cases ***

Test Navigate to Destination
    [Documentation]     Test that navigating updates location and logs decorator text
    [Tags]              Smoke
    ${result}=  Navigate to     ${DESTINATION_1}
    Should Be Equal    ${result}   Arrived at ${DESTINATION_1}
    Location Should Be        ${DESTINATION_1}

Test Recalculate Route
    [Documentation]     Test route recalculation updates location and logs decorator text.
    [Tags]              Regression
    ${result}=          Recalculate Route    ${DESTINATION_2}
    Should Be Equal     ${result}     Route updated to ${DESTINATION_2}
    Location Should Be  ${DESTINATION_2}







