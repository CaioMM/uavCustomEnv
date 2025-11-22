import numpy as np
import onnxruntime as rt
import scipy.io as sio
import os

def normalize(x, settings):
    """Applies the 'mapminmax' normalization."""
    xmin = np.float32(settings.item()[3])
    xmax = np.float32(settings.item()[2])
    ymin = -1
    ymax =  1

    return (ymax-ymin)*(x-xmin)/(xmax-xmin) + ymin

def denormalize(y, settings):
    """Reverses the 'mapminmax' normalization."""
    xmin = np.float32(settings.item()[3])
    xmax = np.float32(settings.item()[2])
    ymin = -1
    ymax =  1

    return (y - ymin) * (xmax - xmin) / (ymax - ymin) + xmin

def predict_snr(input_data):
    """
    Predicts the SNR using the ONNX model, including normalization and denormalization.

    Args:
        input_data (np.ndarray): The input data for the model.
    Returns:
        np.ndarray: The final denormalized SNR predictions.
    """
    model_Path = os.path.join(os.path.dirname(__file__), 'files', 'snrModel_paper_gwo.onnx')
    settings_Path = os.path.join(os.path.dirname(__file__), 'files', 'settings.mat')
    sess = rt.InferenceSession(model_Path)
    mat_contents = sio.loadmat(settings_Path, squeeze_me=True)

    # Extract the settings structures
    input_settings = mat_contents['input_settings']
    output_settings = mat_contents['output_settings']

    # Normalize the input data
    processed_input = normalize(input_data, input_settings)

    # Run prediction with the model
    input_name = sess.get_inputs()[0].name
    raw_output = sess.run(None, {input_name: processed_input})[0]

    # Denormalize the output
    final_output = denormalize(raw_output, output_settings)

    return final_output