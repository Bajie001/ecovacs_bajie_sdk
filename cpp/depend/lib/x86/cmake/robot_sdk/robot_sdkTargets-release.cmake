# SPDX-License-Identifier: Apache-2.0
#----------------------------------------------------------------
# Generated CMake target import file for configuration "Release".
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "robot_sdk::robot_sdk" for configuration "Release"
set_property(TARGET robot_sdk::robot_sdk APPEND PROPERTY IMPORTED_CONFIGURATIONS RELEASE)
set_target_properties(robot_sdk::robot_sdk PROPERTIES
  IMPORTED_LOCATION_RELEASE "${_IMPORT_PREFIX}/lib/librobot_sdk.so.2.1.0"
  IMPORTED_SONAME_RELEASE "librobot_sdk.so.2"
  )

list(APPEND _IMPORT_CHECK_TARGETS robot_sdk::robot_sdk )
list(APPEND _IMPORT_CHECK_FILES_FOR_robot_sdk::robot_sdk "${_IMPORT_PREFIX}/lib/librobot_sdk.so.2.1.0" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
