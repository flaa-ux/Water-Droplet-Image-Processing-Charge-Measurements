import numpy as np 
import matplotlib.pyplot as plt 
import os


def csv_to_numpy(filename, nozzle_size, saline = False):
    """
    Given a directory, return a numpy array with rows containing 
    two columns, time and measured current. This function strips the header
    of table in the given CSV File.
    
    Arguments : 
    filename        : Directory to csv file
    nozzle_size     : string data to denote which nozzle size is used 
    saline          : Boolean denoting whether the experiment was done with a sline

    Returns : 
    np_array        : a numpy array containing all rows in the data set, with the first 
                    row stripped. 
    """
    directory = ""
    if not saline: 
        directory = f"Charge_Measurement_Simulation/Raw_Data/{nozzle_size}/{filename}"
    else :
        directory = f"Charge_Measurement_Simulation/Raw_Data/{nozzle_size}_saline/{filename}"

    np_array = np.loadtxt(directory, delimiter=",", skiprows= 1)

    return np_array 

def moving_average(window_size, data):
    """
    Calculates the moving average of a numpy array to smooth out noise.
    
    Arguments : 
    window_size     : Integer denoting the size of the moving window
    data            : 1-dimensional numpy array containing the raw data

    Returns : 
    np_array        : A numpy array containing the smoothed data values.
    """
    res = []
    for i in range(len(data) - window_size + 1):
        average = sum(data[i: i+window_size]) / window_size

        res.append(average)

    return np.array(res)

def compute_gradient(smoothed_dat, index): 
    """
    Finds the gradient at a specific index using the central difference method.
    
    Arguments : 
    smoothed_dat    : 1-dimensional numpy array of the smoothed data
    index           : Integer index at which the gradient is calculated

    Returns : 
    float           : The calculated gradient value at the given index.
    """
    return (smoothed_dat[index+1] - smoothed_dat[index-1])/2

def find_max_gradient(smoothed_dat):
    """
    Iterates through the smoothed data to find the maximum gradient magnitude.
    
    Arguments : 
    smoothed_dat    : 1-dimensional numpy array of the smoothed data

    Returns : 
    gradient        : The maximum gradient value found in the dataset.
    """
    gradient = - float('inf')
    for i in range (1, len(smoothed_dat) - 1):
        gradient =max(compute_gradient(smoothed_dat, i), gradient)

    return gradient

def set_threshold (smoothed_dat, percent):
    """
    Calculates a threshold value based on a percentage of the maximum gradient 
    found in the data. This is used to identify stable steps.
    
    Arguments : 
    smoothed_dat    : 1-dimensional numpy array of the smoothed data
    percent         : Float representing the fraction (0.0 to 1.0) of the max gradient

    Returns : 
    float           : The calculated threshold value.
    """
    return find_max_gradient(smoothed_dat) * percent

def find_unique_data (threshold_frac, smoothed_dat):
    """
    Identifies stable regions (steps) in the data where the gradient is below 
    a calculated threshold. It averages the values within these regions to 
    extract unique data points.
    
    Arguments : 
    threshold_frac  : Float representing the fraction of max gradient to determine stability
    smoothed_dat    : 1-dimensional numpy array of the smoothed data

    Returns : 
    np_array        : A numpy array containing the averaged values of identified 
                    stable regions.
    """
    
    tolerated_diff = set_threshold(smoothed_dat, threshold_frac)

    right, res = 1, []

    while right < len(smoothed_dat) - 1 : 
        temp_data = []
        
        while right < len(smoothed_dat) -1 and abs(compute_gradient(smoothed_dat, right)) <= tolerated_diff:
            temp_data.append(smoothed_dat[right])
            right = right  + 1

        right = right + 1 

        if len(temp_data) > 5: 
            print(len(temp_data))
            res.append(sum(temp_data)/len(temp_data))
    
    return np.array(res)
        
def linear_regression(x_input, y_input): 
    """
    Uses numpy polyfit to find the best fit linear parameters (slope and intercept).
    
    Arguments : 
    x_input         : Array-like object containing x-axis values
    y_input         : Array-like object containing y-axis values

    Returns : 
    tuple           : A tuple containing (slope, intercept) of the regression line.
    """
    slope, intercept = np.polyfit(x_input, y_input, 1)

    #we can calculate the R^2 value by
    y_pred = [slope * x + intercept for x in x_input]

    y_average = np.mean(y_input)
    error_vector = np.array([abs(y_pred[i] - y_input[i]) for i in range(len(y_pred))])
    variance = np.array([abs(y_average - y_input[i]) for i in range(len(y_input))] )

    SSEr = np.matmul(np.transpose(error_vector), error_vector)
    SSt = np.matmul(np.transpose(variance), variance)

    R_square = 1 - (SSEr)/SSt

    return slope, intercept, R_square


def plot_moving_avg(y_values, title):
    """
    Plots the smoothed current values against a normalized time unit and saves
    the resulting figure to the processed_plots directory. Returns None
    
    Arguments : 
    y_values        : Array-like object containing the y-axis values (smoothed current)
    title           : String to be used as the plot title and filename
    """

    plt.figure()
    plt.plot(y_values, color = "red")
    plt.xlabel("Normalized Time Unit")
    plt.ylabel("Smoothed_Current (A)")
    plt.title(title)
    plt.grid(True)
    if not os.path.exists("Charge_Measurement_Simulation/processed_plots"):
        os.makedirs("Charge_Measurement_Simulation/processed_plots")
    
    plt.savefig(f"Charge_Measurement_Simulation/processed_plots/{title}.png", dpi= 300)
    plt.show()
    plt.show()

def scatter_plot(x, y, lable, title, reg=False, theory_func = None, log_mode = False):
    """
    Creates a scatter plot of x vs y. Optionally calculates and plots a linear 
    regression line, then saves the figure to the processed_plots directory. Returns None
    
    Arguments : 
    x               : Array-like object for x-axis values
    y               : Array-like object for y-axis values
    lable           : Tuple containing strings for (x_label, y_label)
    title           : String to be used as the plot title and filename
    reg             : Boolean indicating whether to plot the regression line
    """
    linear_slope, linear_constant, R_square = linear_regression(x,y)
    continuous_x = np.linspace(x[0], x[-1], 500)
    continuous_y = [linear_constant + linear_slope * x for x in continuous_x]

    x_lable, y_lable = lable
    plt.figure(figsize=(8, 4))
    plt.scatter(x, y, color='red')
    if reg: 
        plt.plot(continuous_x, continuous_y, color = "blue", label = f"y = ({linear_slope}) * x +{linear_constant}")
        plt.text(0.8, 0.1, f"$R^2 = {R_square:.4f}$", 
                 transform=plt.gca().transAxes, 
                 bbox=dict(facecolor='white', alpha=0.8)) # Added box for readability
    if theory_func is not None : 
        predicted_y = theory_func(continuous_x, log_mode = log_mode)
        plt.plot(continuous_x, predicted_y, color = "purple", label = f"Theoretical Model")


    plt.xlabel(x_lable)
    plt.ylabel(y_lable)
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.savefig(title)
    
    if not os.path.exists("Charge_Measurement_Simulation/processed_plots"):
        os.makedirs("Charge_Measurement_Simulation/processed_plots")
    
    plt.savefig(f"Charge_Measurement_Simulation/processed_plots/{title}.png", dpi= 300)
    plt.show()

def theoretical_capacitance_radius(x, log_mode = False) : 
    """
    Given an iterable of radius used, return a numpy array of the theoretical predicted capacitance
    """
    epsilon_0 = 8.85 * 10 **(-12)                   #Permitivitty of Free Space : F/m
    R = 0.4 * 10 ** (-2)                            #(Inner Radius + Outer Radius) /2 : m
    a = 0.3 * 10 ** (-2)                            #Radial thickness of washer : m
    delta = a                                       #Seperation between two washers : m

    def r_to_C(permitivitty, avg_radius, radial_thickness, distance_washer, droplet_radius) : 

        if log_mode : 
            log_cap = droplet_radius + np.log(np.pi * permitivitty * (2 * avg_radius - radial_thickness) * radial_thickness/distance_washer * (1/np.sqrt(avg_radius** 2) - 1/np.sqrt(avg_radius ** 2 + distance_washer ** 2)))
        
        else : 
            log_cap = droplet_radius * np.pi * permitivitty * (2 * avg_radius - radial_thickness) * radial_thickness/distance_washer * (1/np.sqrt(avg_radius** 2) - 1/np.sqrt(avg_radius ** 2 + distance_washer ** 2))

        return log_cap
    
    res =[r_to_C(epsilon_0, R, a, delta, r) for r in x]

    return np.array(res)

if __name__ == "__main__" : 

    #General Working Procedure 

    #1. Set The voltage sweep array done during experiment
    VOLTAGE_SWEEP = np.array([0, 50, 100, 150, 200, 250, 300])
    VOLTAGE_SWEEP2 = np.array([50, 100, 150, 200])
    VOLTAGE_SWEEP3 = np.array([0, 50, 100, 150, 200, 250])

    # # 2. Uncomment all code lines before bullet point 3 to obtain the I-V plot
    # data= csv_to_numpy("saline_120_micron_third_try.csv", "120_micron", saline = True)
    # current_data = data[:, 1]
    
    # #the first parameter here is the window size for the moving average algorithm
    # average_current = moving_average(15, current_data)

    # #the first parameter here is the sensitivity towards gradient change
    # #Read function doc string for more details
    # step_data = find_unique_data(0.5, average_current)

    # lable = ("Induction-Voltage(V)", "Current(A)")

    # #Make sure to change title for every different nozzle size
    # title = "120_Micron_Nozzle_Saline_I-V_Characteristic"

    # #same goes for the moving_average_title 
    # moving_avg_title = "120_micron_saline_Moving Average of Measured Current"

    # scatter_plot(VOLTAGE_SWEEP3,step_data,lable,title,True)
    
    # plot_moving_avg(average_current, moving_avg_title)

    #3. Uncomment all code lines below to plot the Capacitance and Radius relation

    C = np.array([5.2 , 5.31, 8.17]) * 1e-16         # Units : Farads
    R = np.array([36, 42, 56]) * 1e-6                # Units : meter
    R_continuous = np.linspace(21,65, 1000)

    ln_C = [np.log(x) for x in C]
    ln_R = [np.log(x) for x in R]

    lable_log =("Natural Log (Radius)", "Natural Log(Capacitance)")
    title = "Natural Log (Capacitance) vs Natural Log(Radius)_saline"
    scatter_plot(ln_R, ln_C, lable_log,title,True, theory_func= None, log_mode= True)

    # # #plot linearized C and R 
    # scatter_plot(R, C, ("Radius (m)", "Capacitance (F)"), "Capacitance (F) vs Radius (m)", True, theory_func= theoretical_capacitance_radius, log_mode= False)

    
