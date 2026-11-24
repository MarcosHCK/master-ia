%% Fuzzy Logic Tip Calculator Demo
% Inputs:  service quality [1-10], meal appeal [1-10]
% Output:  tip percentage [0-25]
% Each input/output has 3 fuzzy sets: bad, good, excellent
%         (for the output: small, normal, high)
clear; clc; close all;
pkg load fuzzy-logic-toolkit

% Find the FIS beside this script so it works from any current directory.
script_dir = fileparts (mfilename ('fullpath'));
fis = readfis (fullfile (script_dir, 'fuzzy.fis'));

% Example inputs: [service quality, meal appeal], each on a 1-10 scale.
inputs = [7 8];
tip = evalfis (inputs, fis);
fprintf ('Service quality: %.1f/10\n', inputs(1));
fprintf ('Meal appeal:     %.1f/10\n', inputs(2));
fprintf ('Suggested tip:   %.2f%%\n', tip);

% Membership functions and the two-input tip surface.
plotmf (fis, 'input', 1);
gensurf (fis);