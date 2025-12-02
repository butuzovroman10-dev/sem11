#include "StandardMultiplier.h"
#include "StrassenMultiplier.h"
#include "MatrixUtils.h"
#include <iostream>
#include <iomanip>
#include <cmath>
#include <fstream>
#include <vector>

// Функция для сохранения данных в CSV для визуализации
void saveToCSV(const std::vector<std::tuple<int, double, double, double>>& data, 
               const std::string& filename) {
    std::ofstream file(filename);
    if (!file.is_open()) {
        std::cerr << "Ошибка открытия файла " << filename << std::endl;
        return;
    }
    
    file << "size,standard_time,strassen_time,theoretical_ratio" << std::endl;
    for (const auto& [size, time_std, time_str, ratio] : data) {
        file << size << "," << time_std << "," << time_str << "," << ratio << std::endl;
    }
    file.close();
    std::cout << "Данные сохранены в " << filename << std::endl;
}

// Функция для сохранения данных асимптотической сложности
void saveComplexityData() {
    std::ofstream file("asymptotic_data.csv");
    if (!file.is_open()) {
        std::cerr << "Ошибка открытия файла asymptotic_data.csv" << std::endl;
        return;
    }
    
    file << "n,standard_ops,strassen_ops,ratio,savings_percent" << std::endl;
    for (int n = 2; n <= 2048; n *= 2) {
        double standard_ops = pow(n, 3);
        double strassen_ops = pow(n, log2(7));
        double ratio = standard_ops / strassen_ops;
        double savings = (1 - strassen_ops/standard_ops) * 100;
        
        file << n << "," << standard_ops << "," << strassen_ops 
             << "," << ratio << "," << savings << std::endl;
    }
    file.close();
    std::cout << "Данные асимптотической сложности сохранены в asymptotic_data.csv" << std::endl;
}

void demonstrateSmallMatrices() {
    std::cout << "=== Демонстрация на маленьких матрицах 4x4 ===" << std::endl;
    
    // Создаем маленькие матрицы для демонстрации (степень двойки)
    Eigen::MatrixXd A = MatrixUtils::generateSequentialMatrix(4, 4);
    Eigen::MatrixXd B = MatrixUtils::generateSequentialMatrix(4, 4);
    
    std::cout << "Матрица A:" << std::endl;
    MatrixUtils::printMatrix(A);
    std::cout << "\nМатрица B:" << std::endl;
    MatrixUtils::printMatrix(B);
    
    // Стандартное умножение
    auto C_standard = StandardMultiplier::multiply(A, B);
    std::cout << "\nРезультат стандартного умножения:" << std::endl;
    MatrixUtils::printMatrix(C_standard);
    
    // Умножение Штрассена с выводом промежуточных матриц
    StrassenMultiplier::setDebugMode(true);
    auto C_strassen = StrassenMultiplier::multiply(A, B);
    std::cout << "\nРезультат умножения Штрассена:" << std::endl;
    MatrixUtils::printMatrix(C_strassen);
    
    // Вывод промежуточных матриц
    StrassenMultiplier::printIntermediateMatrices();
    
    // Проверка корректности
    bool correct = MatrixUtils::areMatricesEqual(C_standard, C_strassen);
    std::cout << "\nРезультаты совпадают: " << (correct ? "ДА" : "НЕТ") << std::endl;
}

void performanceComparison() {
    std::cout << "\n\n=== Сравнение производительности ===" << std::endl;
    std::cout << "Размер\tСтандартный(сек)\tШтрассен(сек)\tОтношение\tТеор.отношение" << std::endl;
    
    std::vector<std::tuple<int, double, double, double>> performance_data;
    
    // Тестируем на степенях двойки
    for (int size = 64; size <= 512; size *= 2) {
        auto A = MatrixUtils::generateRandomMatrix(size, size, size);
        auto B = MatrixUtils::generateRandomMatrix(size, size, size + 1);
        
        double time_standard = StandardMultiplier::measureTime(A, B);
        double time_strassen = StrassenMultiplier::measureTime(A, B);
        
        // Теоретическое отношение операций
        double theoretical_ops_standard = pow(size, 3);
        double theoretical_ops_strassen = pow(size, log2(7));
        double theoretical_ratio = theoretical_ops_standard / theoretical_ops_strassen;
        
        std::cout << size << "x" << size << "\t" 
                  << std::fixed << std::setprecision(4) << time_standard << "\t\t"
                  << time_strassen << "\t\t"
                  << time_standard / time_strassen << "\t\t"
                  << theoretical_ratio << std::endl;
        
        performance_data.emplace_back(size, time_standard, time_strassen, theoretical_ratio);
    }
    
    // Сохраняем данные для визуализации
    saveToCSV(performance_data, "performance_data.csv");
}

void analyzeAsymptoticBehavior() {
    std::cout << "\n\n=== Анализ асимптотического поведения ===" << std::endl;
    
    // Сохраняем данные для построения графиков
    saveComplexityData();
    
    // Выводим таблицу сравнения
    std::cout << "Теоретическое сравнение количества операций:" << std::endl;
    std::cout << "Размер\tСтандартный O(n³)\tШтрассен O(n²·⁸⁰⁷)\tОтношение\tЭкономия" << std::endl;
    
    for (int n = 2; n <= 1024; n *= 2) {
        double standard_ops = pow(n, 3);
        double strassen_ops = pow(n, log2(7));
        double ratio = standard_ops / strassen_ops;
        double savings = (1 - strassen_ops/standard_ops) * 100;
        
        std::cout << n << "\t" 
                  << std::scientific << std::setprecision(2) << standard_ops << "\t\t"
                  << strassen_ops << "\t\t"
                  << std::fixed << std::setprecision(2) << ratio << "\t\t"
                  << std::setprecision(1) << savings << "%" << std::endl;
    }
}

void generateHTMLReport() {
    std::ofstream html("report.html");
    if (!html.is_open()) {
        std::cerr << "Ошибка создания HTML отчета" << std::endl;
        return;
    }
    
    html << R"(<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Анализ алгоритмов умножения матриц</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            line-height: 1.6;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        h1, h2 {
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        .plot {
            margin: 30px 0;
            border: 1px solid #ddd;
            padding: 20px;
            border-radius: 5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
        }
        .formula {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin: 15px 0;
            font-family: monospace;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Анализ алгоритмов умножения матриц</h1>
        
        <h2>1. Асимптотическая сложность</h2>
        <div class="formula">
            Стандартный алгоритм: O(n³)<br>
            Алгоритм Штрассена: O(n<sup>log₂7</sup>) ≈ O(n²·⁸⁰⁷)
        </div>
        
        <h2>2. Визуализация асимптотической сложности</h2>
        <div id="complexityPlot" class="plot"></div>
        
        <h2>3. Отношение сложностей</h2>
        <div id="ratioPlot" class="plot"></div>
        
        <h2>4. Теоретическая экономия операций</h2>
        <div id="savingsPlot" class="plot"></div>
        
        <h2>5. Сравнительная таблица</h2>
        <table id="comparisonTable">
            <thead>
                <tr>
                    <th>Размер n</th>
                    <th>Стандартный O(n³)</th>
                    <th>Штрассен O(n²·⁸⁰⁷)</th>
                    <th>Отношение</th>
                    <th>Экономия</th>
                </tr>
            </thead>
            <tbody id="tableBody">
            </tbody>
        </table>
        
        <h2>6. Выводы</h2>
        <ul>
            <li>Алгоритм Штрассена имеет лучшую асимптотическую сложность</li>
            <li>Преимущество становится заметным для n > 100</li>
            <li>На практике константные множители могут нивелировать преимущество</li>
            <li>Оптимальный подход: гибридный (Штрассен для больших блоков, стандартный для маленьких)</li>
        </ul>
    </div>
    
    <script>
        // Загрузка данных из CSV
        async function loadData() {
            const response = await fetch('asymptotic_data.csv');
            const text = await response.text();
            const lines = text.split('\n').slice(1);
            
            const nValues = [];
            const standardOps = [];
            const strassenOps = [];
            const ratios = [];
            const savings = [];
            
            lines.forEach(line => {
                if (line.trim()) {
                    const [n, std, stra, ratio, saving] = line.split(',');
                    nValues.push(parseInt(n));
                    standardOps.push(parseFloat(std));
                    strassenOps.push(parseFloat(stra));
                    ratios.push(parseFloat(ratio));
                    savings.push(parseFloat(saving));
                }
            });
            
            return { nValues, standardOps, strassenOps, ratios, savings };
        }
        
        // Построение графиков
        async function createPlots() {
            const data = await loadData();
            
            // График 1: Асимптотическая сложность
            Plotly.newPlot('complexityPlot', [{
                x: data.nValues,
                y: data.standardOps,
                type: 'scatter',
                mode: 'lines+markers',
                name: 'Стандартный O(n³)',
                line: { color: 'blue', width: 3 }
            }, {
                x: data.nValues,
                y: data.strassenOps,
                type: 'scatter',
                mode: 'lines+markers',
                name: 'Штрассен O(n²·⁸⁰⁷)',
                line: { color: 'red', width: 3 }
            }], {
                title: 'Асимптотическая сложность алгоритмов',
                xaxis: { title: 'Размер матрицы (n)', type: 'log' },
                yaxis: { title: 'Количество операций', type: 'log' },
                height: 500
            });
            
            // График 2: Отношение сложностей
            Plotly.newPlot('ratioPlot', [{
                x: data.nValues,
                y: data.ratios,
                type: 'scatter',
                mode: 'lines+markers',
                name: 'O(n³)/O(n²·⁸⁰⁷)',
                line: { color: 'green', width: 3 }
            }], {
                title: 'Отношение вычислительных сложностей',
                xaxis: { title: 'Размер матрицы (n)' },
                yaxis: { title: 'Отношение операций' },
                height: 400
            });
            
            // График 3: Экономия операций
            Plotly.newPlot('savingsPlot', [{
                x: data.nValues,
                y: data.savings,
                type: 'bar',
                name: 'Экономия операций',
                marker: { color: data.savings.map(s => `hsl(${120 + s/100 * 60}, 70%, 50%)`) }
            }], {
                title: 'Экономия операций алгоритмом Штрассена (%)',
                xaxis: { title: 'Размер матрицы (n)', tickvals: data.nValues },
                yaxis: { title: 'Экономия операций (%)' },
                height: 400
            });
            
            // Заполнение таблицы
            const tableBody = document.getElementById('tableBody');
            data.nValues.forEach((n, i) => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${n}</td>
                    <td>${data.standardOps[i].toExponential(2)}</td>
                    <td>${data.strassenOps[i].toExponential(2)}</td>
                    <td>${data.ratios[i].toFixed(2)}</td>
                    <td>${data.savings[i].toFixed(1)}%</td>
                `;
                tableBody.appendChild(row);
            });
        }
        
        createPlots();
    </script>
</body>
</html>)";
    
    html.close();
    std::cout << "HTML отчет создан: report.html" << std::endl;
}

int main() {
    std::cout << "=== Сравнение алгоритмов умножения матриц ===" << std::endl;
    std::cout << "Стандартный алгоритм vs Алгоритм Штрассена" << std::endl;
    
    // Анализ сложности
    StandardMultiplier::analyzeComplexity();
    StrassenMultiplier::analyzeComplexity();
    
    // Демонстрация на маленьких матрицах
    demonstrateSmallMatrices();
    
    // Сравнение производительности
    performanceComparison();
    
    // Анализ асимптотики
    analyzeAsymptoticBehavior();
    
    // Создание HTML отчета с визуализацией
    generateHTMLReport();
    
    // Бенчмарк
    std::cout << "\n\n=== Бенчмарк стандартного алгоритма ===" << std::endl;
    StandardMultiplier::benchmark(256);
    
    std::cout << "\n\n=== Для просмотра визуализации откройте report.html в браузере ===" << std::endl;
    std::cout << "=== Файлы с данными: ===" << std::endl;
    std::cout << "- performance_data.csv - данные производительности" << std::endl;
    std::cout << "- asymptotic_data.csv - данные асимптотической сложности" << std::endl;
    
    return 0;
}