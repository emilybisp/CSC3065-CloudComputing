package main

import (
	"fmt"
	"io"
	"log"
	"net/http"
	"net/url"
	"time"
)

var functionURLs = map[string]string{
	"WordCount":      "http://127.0.0.1",
	"CharCount":      "http://127.0.0.1",
	"VowelCount":     "http://127.0.0.1",
	"ConsonantCount": "http://127.0.0.1",
	"SymbolCouont":   "http://127.0.0.1",
	"AvgWordLength":  "http://127.0.0.1",
}

func handleRequest(rw http.ResponseWriter, req *http.Request) {
	fmt.Printf("[reverse proxy server] received request at: %s\n", time.Now())

	// Parse query parameters
	queryParams := req.URL.Query()
	functionName := queryParams.Get("function")
	inputString := queryParams.Get("string")

	if functionName == "" || inputString == "" {
		http.Error(rw, "Missing function or string parameter", http.StatusBadRequest)
		return
	}

	// Lookup the URL for the function
	if functionURL, found := functionURLs[functionName]; found {
		// Prepare the request to the respective service
		serviceURL, err := url.Parse(functionURL)
		if err != nil {
			http.Error(rw, "Invalid function URL", http.StatusInternalServerError)
			return
		}

		// Append the input string as a query parameter to the service URL
		query := serviceURL.Query()
		query.Set("string", inputString)
		serviceURL.RawQuery = query.Encode()

		// Forward the request to the service
		resp, err := http.Get(serviceURL.String())
		if err != nil {
			http.Error(rw, err.Error(), http.StatusInternalServerError)
			return
		}
		defer resp.Body.Close()

		// Copy the service response back to the original response writer
		rw.WriteHeader(resp.StatusCode)
		io.Copy(rw, resp.Body)
	} else {
		http.Error(rw, "Function not found", http.StatusNotFound)
	}
}

func main() {
	// Define origin server URL (not used in this version)
	_, err := url.Parse("http://127.0.0.1")
	if err != nil {
		log.Fatal("invalid origin server URL")
	}

	reverseProxy := http.HandlerFunc(func(rw http.ResponseWriter, req *http.Request) {
		handleRequest(rw, req)
	})

	log.Fatal(http.ListenAndServe(":8080", reverseProxy))
}
