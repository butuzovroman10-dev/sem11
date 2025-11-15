cmake_minimum_required(VERSION 3.10)
project(MatrixMultiplication)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Опция для использования локальной копии Eigen
option(USE_LOCAL_EIGEN "Use local Eigen library" ON)

if(USE_LOCAL_EIGEN)
    # Скачиваем Eigen если не найден
    include(FetchContent)
    FetchContent_Declare(
        eigen
        URL https://gitlab.com/libeigen/eigen/-/archive/3.4.0/eigen-3.4.0.tar.gz
    )
    FetchContent_MakeAvailable(eigen)
    include_directories(${eigen_SOURCE_DIR})
    message(STATUS "Using local Eigen from ${eigen_SOURCE_DIR}")
else()
    # Ищем системный Eigen
    find_package(Eigen3 REQUIRED)
    include_directories(${Eigen3_INCLUDE_DIRS})
endif()

# Включение директорий проекта
include_directories(include)

# Создание исполняемого файла
add_executable(matrix_multiply
    src/main.cpp
    src/StandardMultiplier.cpp
    src/StrassenMultiplier.cpp
    src/MatrixUtils.cpp
)

# Для системного Eigen
if(NOT USE_LOCAL_EIGEN)
    target_link_libraries(matrix_multiply Eigen3::Eigen)
endif()

# Установка целевой директории
set_target_properties(matrix_multiply PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin
)

# Опции компиляции
target_compile_options(matrix_multiply PRIVATE -O2 -march=native)