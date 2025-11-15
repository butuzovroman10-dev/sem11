#include "MatrixUtils.h"
#include <iostream>
#include <fstream>
#include <random>

Eigen::MatrixXd MatrixUtils::generateRandomMatrix(int rows, int cols, int seed) {
    std::mt19937 gen(seed);
    std::uniform_real_distribution<double> dist(0.0, 10.0);
    
    Eigen::MatrixXd matrix(rows, cols);
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            matrix(i, j) = dist(gen);
        }
    }
    return matrix;
}

Eigen::MatrixXd MatrixUtils::generateSequentialMatrix(int rows, int cols) {
    Eigen::MatrixXd matrix(rows, cols);
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            matrix(i, j) = i * cols + j + 1;
        }
    }
    return matrix;
}

bool MatrixUtils::areMatricesEqual(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B, double tolerance) {
    return A.isApprox(B, tolerance);
}

void MatrixUtils::printMatrix(const Eigen::MatrixXd& matrix, const std::string& name) {
    if (!name.empty()) {
        std::cout << name << " (" << matrix.rows() << "x" << matrix.cols() << "):" << std::endl;
    }
    
    if (matrix.rows() <= 8 && matrix.cols() <= 8) {
        std::cout << matrix << std::endl;
    } else {
        std::cout << "[Matrix too large to display: " << matrix.rows() << "x" << matrix.cols() << "]" << std::endl;
    }
}

void MatrixUtils::saveMatrixToFile(const Eigen::MatrixXd& matrix, const std::string& filename) {
    std::ofstream file(filename);
    if (file.is_open()) {
        file << matrix.rows() << " " << matrix.cols() << std::endl;
        file << matrix;
        file.close();
    }
}

Eigen::MatrixXd MatrixUtils::loadMatrixFromFile(const std::string& filename) {
    std::ifstream file(filename);
    if (!file.is_open()) {
        throw std::runtime_error("Cannot open file: " + filename);
    }
    
    int rows, cols;
    file >> rows >> cols;
    
    Eigen::MatrixXd matrix(rows, cols);
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            file >> matrix(i, j);
        }
    }
    
    file.close();
    return matrix;
}