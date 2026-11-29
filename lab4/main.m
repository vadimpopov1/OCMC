function seq = generateGold(x, y, len)
    seq = zeros(1, len);
    for i = 1:len
        seq(i) = xor(x(5), y(5));
        fb_x = xor(x(4), x(5));
        fb_y = xor(y(2), y(5));
        x = [fb_x, x(1:4)];
        y = [fb_y, y(1:4)];
    end
end

P = 31;

% Вариант 18: x = 18 (10010), y = 25 (11001)
x1 = [1 0 0 1 0];
y1 = [1 1 0 0 1];
gold1 = generateGold(x1, y1, P);
fprintf('1) Исходная последовательность Голда:\n');
fprintf('%d', gold1);
fprintf('\n\n');

gold1_bip = 2 * gold1 - 1;

fprintf('2) Автокорреляция:\n');
[acf, lags] = autocorr(gold1_bip, 'NumLags', P - 1);

for shift = 0:(P-1)
    shifted = circshift(gold1, shift);
    r_cyclic = sum(gold1 == shifted) - sum(gold1 ~= shifted);
    r_cyclic = r_cyclic / P;
    fprintf('Сдвиг %2d: циклическая = %7.4f | autocorr(lag=%2d) = %7.4f\n', shift, r_cyclic, shift, acf(shift + 1));
end

% Новая последовательность: x = 19 (10011), y = 20 (10100)
x2 = [1 0 0 1 1];
y2 = [1 0 1 0 0];
gold2 = generateGold(x2, y2, P);
gold2_bip = 2 * gold2 - 1;

fprintf('\n3) Новая последовательность Голда:\n');
fprintf('%d', gold2);
fprintf('\n\n');

[xcf, xlags] = xcorr(gold1_bip, gold2_bip, 'normalized');
zero_lag_idx = find(xlags == 0);
fprintf('4) Взаимная корреляция (xcorr при lag = 0): %.4f\n', xcf(zero_lag_idx));

figure('Name', 'Автокорреляция последовательности Голда', 'Color', 'w');
stem(lags, acf, 'filled', 'LineWidth', 1.5);
grid on;
title('Автокорреляционная функция последовательности Голда');
xlabel('Величина задержки');
ylabel('Нормированная автокорреляция');
ylim([-0.5 1.1]);
