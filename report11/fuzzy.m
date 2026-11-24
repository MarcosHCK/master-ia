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
inputs = [3];
temp = evalfis (inputs, fis);
fprintf ('Voltage: %.1fv\n', inputs(1));
fprintf ('Temperature: %.2f degrees\n', temp);

% Membership functions and the two-input tip surface.
plotmf (fis, 'input', 1);
gensurf (fis);