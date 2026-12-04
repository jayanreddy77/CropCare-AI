
import 'dart:convert';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:camera/camera.dart';
import 'package:image_picker/image_picker.dart';
import 'package:http/http.dart' as http;
import 'package:http_parser/http_parser.dart';

const String apiUrl = 'http://127.0.0.1:8000/predict';

void main() {
  runApp(const CropCareApp());
}

class CropCareApp extends StatelessWidget {
  const CropCareApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'CropCare AI',
      theme: ThemeData(
        primaryColor: const Color(0xFF198754),
        scaffoldBackgroundColor: const Color(0xFFF5F9F4),
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF198754),
        ),
        useMaterial3: true,
      ),
      home: const HomeScreen(),
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final ImagePicker picker = ImagePicker();

  Uint8List? imageBytes;
  String imageName = '';

  CameraController? cameraController;

  bool cameraReady = false;
  bool cameraLoading = false;
  bool isDetecting = false;

  Map<String, dynamic>? prediction;
  Map<String, dynamic>? diseaseInfo;

  List<dynamic> otherPredictions = [];

  String? errorMessage;

  static const Color green = Color(0xFF198754);

  Future<void> chooseGallery() async {
    try {
      final XFile? file = await picker.pickImage(
        source: ImageSource.gallery,
        imageQuality: 90,
      );

      if (file == null) return;

      final bytes = await file.readAsBytes();

      setState(() {
        imageBytes = bytes;
        imageName = file.name;
        prediction = null;
        diseaseInfo = null;
        otherPredictions = [];
        errorMessage = null;
      });

    } catch (e) {
      showMessage('Unable to select image: $e');
    }
  }

  Future<void> openCamera() async {
    try {
      setState(() {
        cameraLoading = true;
      });

      final cameras = await availableCameras();

      if (cameras.isEmpty) {
        showMessage('No camera found on this device.');
        return;
      }

      final controller = CameraController(
        cameras.first,
        ResolutionPreset.medium,
        enableAudio: false,
      );

      await controller.initialize();

      if (!mounted) {
        await controller.dispose();
        return;
      }

      setState(() {
        cameraController = controller;
        cameraReady = true;
      });

    } catch (e) {
      showMessage('Camera error: $e');
    } finally {
      if (mounted) {
        setState(() {
          cameraLoading = false;
        });
      }
    }
  }

  Future<void> capturePhoto() async {
    if (cameraController == null ||
        !cameraController!.value.isInitialized) {
      return;
    }

    try {
      final XFile photo = await cameraController!.takePicture();
      final bytes = await photo.readAsBytes();

      setState(() {
        imageBytes = bytes;
        imageName = photo.name;
        prediction = null;
        diseaseInfo = null;
        otherPredictions = [];
        errorMessage = null;
      });

      await closeCamera();

    } catch (e) {
      showMessage('Unable to capture photo: $e');
    }
  }

  Future<void> closeCamera() async {
    await cameraController?.dispose();

    if (!mounted) return;

    setState(() {
      cameraController = null;
      cameraReady = false;
    });
  }

  void removeImage() {
    setState(() {
      imageBytes = null;
      imageName = '';
      prediction = null;
      diseaseInfo = null;
      otherPredictions = [];
      errorMessage = null;
    });
  }

  Future<void> detectDisease() async {
    if (imageBytes == null) {
      showMessage('Please select or capture an image first.');
      return;
    }

    setState(() {
      isDetecting = true;
      prediction = null;
      diseaseInfo = null;
      otherPredictions = [];
      errorMessage = null;
    });

    try {
      final uri = Uri.parse(apiUrl);

      final request = http.MultipartRequest('POST', uri);

      final String extension =
          imageName.toLowerCase().split('.').last;

      final String mimeType =
          extension == 'png' ? 'png' : 'jpeg';

      request.files.add(
        http.MultipartFile.fromBytes(
          'file',
          imageBytes!,
          filename: imageName.isEmpty ? 'plant.jpg' : imageName,
          contentType: MediaType('image', mimeType),
        ),
      );

      final streamedResponse = await request.send().timeout(
        const Duration(seconds: 120),
      );

      final response = await http.Response.fromStream(
        streamedResponse,
      );

      if (response.statusCode != 200) {
        throw Exception(
          'Server error ${response.statusCode}: ${response.body}',
        );
      }

      final Map<String, dynamic> data =
          jsonDecode(response.body);

      if (data['detected'] != true) {
        setState(() {
          errorMessage = data['message'] ??
              'No disease detected. Try another clear image.';
        });
        return;
      }

      final dynamic info = data['disease_information'];

      setState(() {
        prediction = data['prediction'] != null
            ? Map<String, dynamic>.from(data['prediction'])
            : null;

        diseaseInfo = info is Map
            ? Map<String, dynamic>.from(info)
            : null;

        otherPredictions =
            data['other_predictions'] ?? [];
      });

    } catch (e) {
      setState(() {
        errorMessage =
            'Unable to detect disease. Check your backend connection.\n\n$e';
      });
    } finally {
      if (mounted) {
        setState(() {
          isDetecting = false;
        });
      }
    }
  }

  void showMessage(String message) {
    if (!mounted) return;

    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text(message)),
    );
  }

  Widget sectionTitle(String title, IconData icon) {
    return Row(
      children: [
        Icon(icon, color: green),
        const SizedBox(width: 8),
        Expanded(
          child: Text(
            title,
            style: const TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.bold,
              color: Color(0xFF24452F),
            ),
          ),
        ),
      ],
    );
  }

  Widget informationCard(
    String title,
    String content,
    IconData icon,
  ) {
    return Container(
      width: double.infinity,
      margin: const EdgeInsets.only(top: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: Colors.green.shade100),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          sectionTitle(title, icon),
          const SizedBox(height: 10),
          Text(
            content.isEmpty ? 'Information not available.' : content,
            style: const TextStyle(
              fontSize: 14,
              height: 1.5,
              color: Color(0xFF526354),
            ),
          ),
        ],
      ),
    );
  }

  Widget resultSection() {
    if (prediction == null) {
      return const SizedBox.shrink();
    }

    final String disease =
        prediction!['disease']?.toString() ?? 'Unknown';

    final String confidence =
        prediction!['confidence']?.toString() ?? 'N/A';

    final String symptoms =
        diseaseInfo?['symptoms']?.toString() ??
        'Information not available.';

    final String causes =
        diseaseInfo?['causes']?.toString() ??
        'Information not available.';

    final String prevention =
        diseaseInfo?['prevention']?.toString() ??
        'Information not available.';

    final String treatment =
        diseaseInfo?['treatment']?.toString() ??
        'Consult a local agricultural expert.';

    final String fertilizer =
        diseaseInfo?['fertilizer_recommendation']?.toString() ??
        'No fertilizer recommendation available. Use soil testing and local agricultural guidance.';

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const SizedBox(height: 24),

        sectionTitle('Detection Results', Icons.analytics_outlined),

        Container(
          width: double.infinity,
          margin: const EdgeInsets.only(top: 14),
          padding: const EdgeInsets.all(18),
          decoration: BoxDecoration(
            color: const Color(0xFFE5F5E9),
            borderRadius: BorderRadius.circular(18),
            border: Border.all(color: Colors.green.shade200),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'Detected Class',
                style: TextStyle(color: Colors.black54),
              ),
              const SizedBox(height: 6),
              Text(
                disease.replaceAll('_', ' ').toUpperCase(),
                style: const TextStyle(
                  fontSize: 19,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF176B3A),
                ),
              ),
              const SizedBox(height: 14),
              Text(
                'Model confidence: $confidence%',
                style: const TextStyle(
                  fontWeight: FontWeight.w600,
                ),
              ),
              const SizedBox(height: 8),
              const Text(
                'AI prediction is an estimate, not a confirmed agricultural diagnosis.',
                style: TextStyle(
                  fontSize: 12,
                  color: Colors.black54,
                ),
              ),
            ],
          ),
        ),

        informationCard(
          'Symptoms',
          symptoms,
          Icons.visibility_outlined,
        ),

        informationCard(
          'Possible Causes',
          causes,
          Icons.science_outlined,
        ),

        informationCard(
          'Prevention',
          prevention,
          Icons.shield_outlined,
        ),

        informationCard(
          'Treatment Guidance',
          treatment,
          Icons.medical_services_outlined,
        ),

        Container(
          width: double.infinity,
          margin: const EdgeInsets.only(top: 14),
          padding: const EdgeInsets.all(18),
          decoration: BoxDecoration(
            color: const Color(0xFFEAF7EC),
            borderRadius: BorderRadius.circular(18),
            border: Border.all(color: Colors.green.shade200),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              sectionTitle(
                'Fertilizer Recommendation',
                Icons.eco_outlined,
              ),
              const SizedBox(height: 12),
              Text(
                fertilizer,
                style: const TextStyle(
                  fontSize: 14,
                  height: 1.5,
                  color: Color(0xFF31553A),
                ),
              ),
              const SizedBox(height: 12),
              const Text(
                'Note: Fertilizer supports plant nutrition; it does not cure infectious diseases or control pests. Confirm nutrient requirements through soil testing.',
                style: TextStyle(
                  fontSize: 12,
                  color: Colors.black54,
                  height: 1.4,
                ),
              ),
            ],
          ),
        ),

        if (otherPredictions.isNotEmpty) ...[
          const SizedBox(height: 20),
          sectionTitle(
            'Other Model Predictions',
            Icons.list_alt,
          ),
          const SizedBox(height: 8),
          ...otherPredictions.map((item) {
            return ListTile(
              contentPadding: EdgeInsets.zero,
              title: Text(
                item['disease']
                    .toString()
                    .replaceAll('_', ' '),
              ),
              trailing: Text(
                '${item['confidence']}%',
                style: const TextStyle(
                  fontWeight: FontWeight.bold,
                ),
              ),
            );
          }),
        ],
      ],
    );
  }

  @override
  void dispose() {
    cameraController?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: green,
        foregroundColor: Colors.white,
        elevation: 0,
        title: const Row(
          children: [
            Icon(Icons.eco),
            SizedBox(width: 10),
            Text(
              'CropCare AI',
              style: TextStyle(fontWeight: FontWeight.bold),
            ),
          ],
        ),
      ),

      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'Smart Plant Disease Detection',
                style: TextStyle(
                  fontSize: 23,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF24452F),
                ),
              ),

              const SizedBox(height: 8),

              const Text(
                'Upload or capture a plant image to identify possible diseases and view crop care guidance.',
                style: TextStyle(
                  fontSize: 14,
                  height: 1.5,
                  color: Colors.black54,
                ),
              ),

              const SizedBox(height: 24),

              Container(
                width: double.infinity,
                padding: const EdgeInsets.all(18),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.green.shade100),
                ),
                child: Column(
                  children: [
                    if (cameraReady &&
                        cameraController != null)
                      ClipRRect(
                        borderRadius: BorderRadius.circular(15),
                        child: AspectRatio(
                          aspectRatio:
                              cameraController!.value.aspectRatio,
                          child: CameraPreview(cameraController!),
                        ),
                      )
                    else if (imageBytes != null)
                      ClipRRect(
                        borderRadius: BorderRadius.circular(15),
                        child: Image.memory(
                          imageBytes!,
                          width: double.infinity,
                          height: 250,
                          fit: BoxFit.cover,
                        ),
                      )
                    else
                      Container(
                        height: 210,
                        width: double.infinity,
                        decoration: BoxDecoration(
                          color: const Color(0xFFF0F7F0),
                          borderRadius: BorderRadius.circular(15),
                        ),
                        child: const Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(
                              Icons.add_a_photo_outlined,
                              size: 55,
                              color: green,
                            ),
                            SizedBox(height: 12),
                            Text(
                              'Select a plant image',
                              style: TextStyle(
                                color: Color(0xFF526354),
                                fontSize: 15,
                              ),
                            ),
                          ],
                        ),
                      ),

                    if (imageBytes != null) ...[
                      const SizedBox(height: 10),
                      Text(
                        imageName,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                    ],

                    const SizedBox(height: 18),

                    if (cameraReady) ...[
                      SizedBox(
                        width: double.infinity,
                        child: ElevatedButton.icon(
                          onPressed: capturePhoto,
                          icon: const Icon(Icons.camera),
                          label: const Text('Capture Photo'),
                          style: ElevatedButton.styleFrom(
                            backgroundColor: green,
                            foregroundColor: Colors.white,
                            padding: const EdgeInsets.all(14),
                          ),
                        ),
                      ),
                      TextButton(
                        onPressed: closeCamera,
                        child: const Text('Close Camera'),
                      ),
                    ] else ...[
                      Row(
                        children: [
                          Expanded(
                            child: OutlinedButton.icon(
                              onPressed: chooseGallery,
                              icon: const Icon(Icons.photo_library),
                              label: const Text('Gallery'),
                              style: OutlinedButton.styleFrom(
                                foregroundColor: green,
                                padding: const EdgeInsets.all(13),
                              ),
                            ),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: OutlinedButton.icon(
                              onPressed: cameraLoading
                                  ? null
                                  : openCamera,
                              icon: const Icon(Icons.camera_alt),
                              label: Text(
                                cameraLoading
                                    ? 'Opening...'
                                    : 'Camera',
                              ),
                              style: OutlinedButton.styleFrom(
                                foregroundColor: green,
                                padding: const EdgeInsets.all(13),
                              ),
                            ),
                          ),
                        ],
                      ),
                    ],

                    if (imageBytes != null && !cameraReady) ...[
                      const SizedBox(height: 12),

                      SizedBox(
                        width: double.infinity,
                        child: ElevatedButton.icon(
                          onPressed:
                              isDetecting ? null : detectDisease,
                          icon: isDetecting
                              ? const SizedBox(
                                  height: 18,
                                  width: 18,
                                  child: CircularProgressIndicator(
                                    strokeWidth: 2,
                                    color: Colors.white,
                                  ),
                                )
                              : const Icon(Icons.search),
                          label: Text(
                            isDetecting
                                ? 'Detecting Disease...'
                                : 'Detect Disease',
                          ),
                          style: ElevatedButton.styleFrom(
                            backgroundColor: green,
                            foregroundColor: Colors.white,
                            padding: const EdgeInsets.all(15),
                          ),
                        ),
                      ),

                      TextButton.icon(
                        onPressed: removeImage,
                        icon: const Icon(Icons.delete_outline),
                        label: const Text('Remove Image'),
                        style: TextButton.styleFrom(
                          foregroundColor: Colors.red,
                        ),
                      ),
                    ],
                  ],
                ),
              ),

              if (errorMessage != null) ...[
                const SizedBox(height: 18),
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.all(15),
                  decoration: BoxDecoration(
                    color: Colors.red.shade50,
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Text(
                    errorMessage!,
                    style: const TextStyle(color: Colors.red),
                  ),
                ),
              ],

              resultSection(),

              const SizedBox(height: 30),

              const Center(
                child: Text(
                  'CropCare AI • Smart Agriculture Assistant',
                  style: TextStyle(
                    fontSize: 12,
                    color: Colors.black45,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
