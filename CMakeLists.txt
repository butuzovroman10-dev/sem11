cmake_minimum_required(VERSION 3.10)
project(MatrixMultiplication)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Поиск Eigen
find_package(Eigen3 REQUIRED)

# Включение директорий
include_directories(include)
include_directories(${Eigen3_INCLUDE_DIRS})

# Исполняемый файл
add_executable(matrix_multiply
    src/main.cpp
    src/StandardMultiplier.cpp
    src/StrassenMultiplier.cpp
    src/MatrixUtils.cpp
)

# Связывание с Eigen
target_link_libraries(matrix_multiply Eigen3::Eigen)

# Установка целевой директории
set_target_properties(matrix_multiply PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin
)

# Создание директории для отчетов
add_custom_command(TARGET matrix_multiply POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E make_directory ${CMAKE_BINARY_DIR}/reports
)

# Копирование HTML отчета после сборки
add_custom_command(TARGET matrix_multiply POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy
    ${CMAKE_SOURCE_DIR}/python/report_enhanced.html
    ${CMAKE_BINARY_DIR}/report.html
    COMMENT "Копирование HTML отчета"
)