#pragma once
#include <Eigen/Dense>
#include <vector>
#include <string>

class MatrixUtils {
public:
    static Eigen::MatrixXd generateRandomMatrix(int rows, int cols, int seed = 42);
    static Eigen::MatrixXd generateSequentialMatrix(int rows, int cols);
    static bool areMatricesEqual(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B, double tolerance = 1e-6);
    static void printMatrix(const Eigen::MatrixXd& matrix, const std::string& name = "");
    static void saveMatrixToFile(const Eigen::MatrixXd& matrix, const std::string& filename);
    static Eigen::MatrixXd loadMatrixFromFile(const std::string& filename);
};