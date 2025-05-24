cmake_minimum_required(VERSION 3.5)
idf_component_register(SRCS "foo.c" "bar.c")
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
project(example-ds18x20)
