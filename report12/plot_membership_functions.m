function output_paths = plot_membership_functions (output_dir)
  %PLOT_MEMBERSHIP_FUNCTIONS Save a separate MF plot for each FIS variable.
  %
  %   plot_membership_functions (OUTPUT_DIR)
  %
  % Writes one PNG per input/output variable, named after that variable, into
  % OUTPUT_DIR. The directory is created if it does not already exist.

  script_dir = fileparts (mfilename ('fullpath'));
  fis_path = fullfile (script_dir, 'system.fis');

  if (nargin < 1 || isempty (output_dir))
    error ('An output directory is required.');
  endif

  output_dir = char (output_dir);
  if (exist (output_dir, 'dir') != 7)
    [ok, message] = mkdir (output_dir);
    if (!ok)
      error ('Could not create output directory %s: %s', output_dir, message);
    endif
  endif

  if (exist ('OCTAVE_VERSION', 'builtin'))
    pkg load fuzzy-logic-toolkit
  endif

  fis = readfis (fis_path);
  num_inputs = numel (fis.input);
  num_outputs = numel (fis.output);
  num_variables = num_inputs + num_outputs;

  if (num_variables != 8)
    error ('Expected 8 variables (4 inputs and 4 outputs), found %d.', ...
           num_variables);
  endif

  output_paths = cell (1, num_variables);

  for variable_index = 1:num_variables
    if (variable_index <= num_inputs)
      variable = fis.input(variable_index);
      variable_kind = 'Input';
    else
      output_index = variable_index - num_inputs;
      variable = fis.output(output_index);
      variable_kind = 'Output';
    endif

    figure_handle = figure ('Name', sprintf ('%s: %s', ...
                                              variable_kind, variable.name), ...
                            'NumberTitle', 'off', 'Color', 'white');
    axes_handle = axes ('parent', figure_handle);
    hold (axes_handle, 'on');

    x = linspace (variable.range(1), variable.range(2), 1001);
    for mf_index = 1:numel (variable.mf)
      mf = variable.mf(mf_index);
      y = evalmf (x, mf.params, mf.type);
      plot (axes_handle, x, y, 'LineWidth', 1.5, ...
            'DisplayName', mf.name);
    endfor

    title (axes_handle, sprintf ('%s: %s', variable_kind, variable.name));
    xlabel (axes_handle, variable.name);
    ylabel (axes_handle, 'Membership');
    xlim (axes_handle, variable.range);
    ylim (axes_handle, [-0.05 1.05]);
    grid (axes_handle, 'on');
    legend_handle = legend (axes_handle, 'show');
    set (legend_handle, 'Location', 'northeast');
    hold (axes_handle, 'off');

    filename = regexprep (variable.name, '[^A-Za-z0-9_.-]', '_');
    output_paths{variable_index} = fullfile (output_dir, ...
                                             [filename '.png']);
    print (figure_handle, output_paths{variable_index}, '-dpng', '-r150');
    fprintf ('Saved %s plot to %s\n', variable.name, ...
             output_paths{variable_index});
    close (figure_handle);
  endfor
endfunction