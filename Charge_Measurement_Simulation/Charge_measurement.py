import numpy as np
import matplotlib.pyplot as plt 


#global_variables
q = 1 * 10**(-15)        #1 femtocoulomb
v = 3.8                 # 3.8 cm/s : Droplet Terminal Velocity
a = 9                   # 9 cm : Radius of Inner Beaker
a_hole = 2              # 2 cm : Radius of Hole 
h = 18                  # 18 cm : Height of Inner Beaker
drop_time = h / 3.8 

def current_function (time):
    """
    Returns the derived current_function as a function of time. 
    time < 0 represents the droplet before passing the
    imaginary circle of the inner beaker
    time > 0 represents the droplet after passing the circle 
    of the inner beaker
    """
    if time <= 0 :
        i = q * v/2 * a_hole**2  * 1/(a_hole**2 + v**2 * time**2)**(3/2)
        return i 
    
    elif time <= drop_time:
        i = q * v/2 * a**2  * 1/(a**2 + v**2 * time**2)**(3/2)
        return i
    
    else: 
        return 0


def single_droplet_response(time_start, time_stop, sample_count):
    """
    Returns a numpy array containing the single droplet response
    from time_start to time_stop with some sample_counts
    """
    res = []
    delta_time = (time_stop - time_start) /(sample_count - 1)
    for i in range(sample_count):
        res.append(current_function(time_start + delta_time * i))
    
    return np.array(res)

def multiple_droplet_response(time_start, time_stop, droplet_frequency):
    """
    Returns a list of np.arrays containing the shifted single_droplet_response.
    """
    res = []
    time_step = 1/ droplet_frequency

    #shift by some time_step (don't do entire plotting range)
    number_of_loops = int((time_stop - time_start)*0.8/ time_step) 
    mid = number_of_loops//2

    for i in range(number_of_loops):
        if i <= mid : 
            res.append(single_droplet_response(
                time_start + i * time_step, time_stop + i * time_step, 10000))
        else:
            res.append(single_droplet_response(
                time_start - (i-mid) * time_step, time_stop -(i-mid) * time_step, 10000))

    
    return res 

def superimposed_response(time_start, time_stop, droplet_frequency):
    """
    Returns the np.array of all summed_elements from the multiple_droplet_response
    """

    temp_res = multiple_droplet_response(time_start, time_stop, droplet_frequency)
    res = np.array([0] * len(temp_res[0]))
    for element in temp_res :
        res = res + element
    
    return res 



# Plot multiple droplet responses on the same time axis (-10 to 10)
total_signal = superimposed_response(-20, 20, 10)
single_response = single_droplet_response(-10,10, 10000)

def single_signal_plot():
    single_response = single_droplet_response(-10,10, 10000)
    time_axis = np.linspace(-10, 10, 10000)
    plt.figure(figsize=(8,5))
    plt.plot(time_axis, single_response, color="red", label=f"Single_signal")
    plt.axvline(x = drop_time, color = "#FF7F7F", linestyle = "--", label = "beaker_contact")
    plt.title("Single Current Signal response")
    plt.xlabel("Time (s)")
    plt.ylabel("Current (A)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig("figures_charge_signal/single_charge_curve.png", dpi = 300)
    plt.show()

def multiple_signal_plot():
    responses = multiple_droplet_response(-20, 20, 5)  # example frequency
    plt.figure(figsize=(8,5))
    colors = plt.cm.plasma(np.linspace(0, 1, len(responses)))

    time_axis = np.linspace(-20, 20, 10000)

    for i, response in enumerate(responses):
        plt.plot(time_axis, response, color=colors[i])

    plt.title("Multiple Droplet Current Responses (Same Time Axis)")
    plt.xlabel("Time (s)")
    plt.ylabel("Current (A)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig("figures_charge_signal/multiple_charge_curve.png", dpi = 300)
    plt.show()

def superimposed_signal_plot():
    total_signal = superimposed_response(-20, 20, 3.5)
    time_axis = np.linspace(-20, 20, 10000)
    plt.figure(figsize=(8,5))
    plt.plot(time_axis, total_signal, color="red", label=f"total_signal")
    plt.title("Superimposed Time Response")
    plt.xlabel("Time (s)")
    plt.ylabel("Current (A)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.savefig("figures_charge_signal/superimposed_curve_2hz.png", dpi = 300)
    plt.show()

single_signal_plot()
multiple_signal_plot()
superimposed_signal_plot()



